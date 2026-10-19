"""idm-ring: the Intelligent Driver Model on Sugiyama et al.'s ring, with Table I parameters.

Asks whether the freeway parameters of Treiber, Hennecke and Helbing (2000, Table I) reproduce
the ring experiment of Sugiyama et al. (2008): 22 or 23 cars on a single-lane 230 m ring,
and which driver parameters on a grid would reproduce it.
Writes one signal table to $YIDAM_OUT/.yidam/computed/idm-ring.yml. Standard library only;
deterministic for a given script, because the perturbation is seeded.

The parameters are carried here rather than read from the corpus because the model node holds
them as prose in `formulation`; each one names where it is stated.
"""

import cmath
import math
import os
import random

# Treiber, Hennecke and Helbing 2000, Table I (model/intelligent-driver-model.yml).
V0 = 120 / 3.6   # desired speed, m/s
T = 1.6          # safe time headway, s
A = 0.73         # maximum acceleration, m/s²
B = 1.67         # comfortable deceleration, m/s²
DELTA = 4        # acceleration exponent
S0 = 2.0         # jam distance, m (s1 = 0)
LENGTH = 5.0     # vehicle length, m

# Sugiyama et al. 2008 (finding/sugiyama-2008-jam-without-bottleneck.yml).
RING = 230.0     # circumference, m
CARS = (22, 23)  # the two runs reported

# Run settings. None of these comes from a source; each is a choice of this calculator.
DT = 0.05            # integration step, s (ballistic update)
DURATION = 1200.0    # simulated time, s
SAMPLE = 0.5         # sampling interval, s
FIT_WINDOW = 300.0   # final seconds over which the wave speed is fitted
SEED = 1
# The initial state is the model's own uniform equilibrium for the ring's spacing, with each car
# displaced by up to ±PERTURBATION m. Sugiyama et al. say only "almost evenly spaced".
PERTURBATION = 0.1
# Sensitivity, outside the Table I run: the car length (Sugiyama's vehicles are not described in
# the source read) and the size of the initial perturbation.
SENSITIVITY_LENGTHS = (4.5, 4.0)
SENSITIVITY_PERTURBATION = 1.0

# Refit, outside the Table I run: a grid of driver parameters (v0 km/h, T s, a m/s², b m/s²,
# s0 m), each run with 22 cars and the Table I perturbation, tested against what Sugiyama et
# al. report: cars cruising at "about 30 km/h" before the jam, about 40 km/h outside the
# cluster, "a jam of five vehicles" that stop, and a cluster that "travels backward with a
# velocity of roughly 20 km h−1" (finding/sugiyama-2008-jam-without-bottleneck.yml; the
# 40 km/h is in catalog/sugiyama-2008.md). The grid
# and the bands below are choices of this calculator, not of either source.
REFIT_GRID = {
    "v0_kmh": (50, 60, 120),
    "t_s": (0.4, 0.5, 0.6, 0.7, 1.0),
    "a_ms2": (1.0, 1.5),
    "b_ms2": (2.0, 3.0),
    "s0_m": (1.0, 1.5, 2.0),
}
REFIT_BANDS = {
    "equilibrium_speed_kmh": (25.0, 35.0),
    "max_speed_kmh": (35.0, 45.0),
    "stopped_max": (3, 8),
    "wave_speed_kmh": (-23.0, -17.0),
}
STOPPED = 1 / 3.6    # a car below 1 km/h counts as stopped, m/s
MODES = (1, 2, 3)    # Fourier modes of speed around the ring tracked for the wave; k jams give mode k

# Draws, outside the Table I run: the same runs repeated over many draws of the ±PERTURBATION m
# displacement, run longer so that each settles. The Table I set is run with 22 and 23 cars; the
# first fitting refit set (in grid order) with 22 cars, for DURATION. The seeds and the
# long duration are choices of this calculator.
DRAW_SEEDS = range(1, 51)
DRAW_DURATION = 7200.0

# Reaction delay, outside the Table I run: Treiber, Kesting and Helbing 2006
# (catalog/treiber-kesting-helbing-2006-delays-anticipation.md) evaluate every stimulus at t − τ,
# interpolated between steps. Their §3.1 platoon is the check: 100 cars behind a lead that holds
# 15.34 m/s for 1000 s, then slows at 0.7 m/s² to 14.0 m/s, to 2500 s, with v0 32 m/s, T 1.5 s,
# a 1, b 1.5, s0 2 m and a 0.1 s step; stable means |acceleration| below 2 m/s² throughout and
# below 0.01 m/s² at the end, crashed means a gap below zero. The grids are this calculator's.
DELAYS = tuple(round(0.05 * i, 2) for i in range(31))           # ring, 0–1.5 s
PLATOON_DELAYS = tuple(round(0.05 * i, 2) for i in range(41))   # platoon, 0–2 s
DELAY_B = (0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0)
PLATOON_PARAMS = (32.0, 1.5, 1.0, 1.5, 2.0)                     # v0, T, a, b, s0
PLATOON = {"cars": 100, "v_lead": 15.34, "v_end": 14.0, "decel": 0.7, "brake_at": 1000.0,
           "duration": 2500.0, "dt": 0.1, "end_window": 10.0}
# The pooled IDM fit to Lankershim followers, as its rounded signals state it
# (finding/idm-urban-arterial-fit.yml; .yidam/computed/ngsim-arterial.yml), in params order.
LANKERSHIM = (72 / 3.6, 1.11, 3.81, 1.09, 2.98)


def equilibrium_speed(gap, v0, t, s0, delta):
    lo, hi = 0.0, v0
    for _ in range(80):
        mid = (lo + hi) / 2
        if 1 - (mid / v0) ** delta - ((s0 + mid * t) / gap) ** 2 > 0:
            lo = mid
        else:
            hi = mid
    return lo


def simulate(cars, length, perturbation, params=None, seed=SEED, duration=DURATION, tau=0.0):
    """With tau > 0 every car's stimuli are read tau earlier; a gap at or below zero ends the run."""
    V0, T, A, B, S0 = params or (globals()["V0"], globals()["T"], globals()["A"], globals()["B"], globals()["S0"])
    spacing = RING / cars
    v_eq = equilibrium_speed(spacing - length, V0, T, S0, DELTA)
    rng = random.Random(seed)
    x = [i * spacing + rng.uniform(-perturbation, perturbation) for i in range(cars)]
    v = [v_eq] * cars
    root_ab = 2 * math.sqrt(A * B)
    every = round(SAMPLE / DT)
    samples = []  # (t, mean, sd, min, Fourier modes of speed, max, cars stopped)
    lag = int(tau / DT + 1e-9)
    beta = tau / DT - lag
    history = []  # (gaps, speeds, approach rates) per step, newest last
    for k in range(1, round(duration / DT) + 1):
        acc = []
        if tau > 0:
            gaps = [(x[(i + 1) % cars] - x[i]) % RING - length for i in range(cars)]
            if min(gaps) <= 0:
                return v_eq, samples, (k - 1) * DT
            history.append((gaps, v[:], [v[i] - v[(i + 1) % cars] for i in range(cars)]))
            if len(history) > lag + 2:
                history.pop(0)
            now = history[max(len(history) - 1 - lag, 0)]
            before = history[max(len(history) - 2 - lag, 0)]
            for i in range(cars):
                gap, vi, dv = ((1 - beta) * now[q][i] + beta * before[q][i] for q in range(3))
                desired = S0 + max(0.0, vi * T + vi * dv / root_ab)
                acc.append(A * (1 - (vi / V0) ** DELTA - (desired / max(gap, 1e-3)) ** 2))
        else:
            for i in range(cars):
                j = (i + 1) % cars
                gap = max((x[j] - x[i]) % RING - length, 1e-3)
                desired = S0 + max(0.0, v[i] * T + v[i] * (v[i] - v[j]) / root_ab)
                acc.append(A * (1 - (v[i] / V0) ** DELTA - (desired / gap) ** 2))
        for i in range(cars):
            nv = v[i] + acc[i] * DT
            if nv < 0:  # stop within the step rather than reverse
                x[i] += -v[i] ** 2 / (2 * acc[i])
                nv = 0.0
            else:
                x[i] += (v[i] + nv) / 2 * DT
            v[i] = nv
        if k % every == 0:
            mean = sum(v) / cars
            sd = math.sqrt(sum((u - mean) ** 2 for u in v) / cars)
            modes = [sum(v[i] * cmath.exp(-2j * math.pi * m * x[i] / RING) for i in range(cars))
                     for m in MODES]
            samples.append((k * DT, mean, sd, min(v), modes, max(v),
                            sum(u < STOPPED for u in v)))
    return v_eq, samples, None


def wave_speed(samples, duration=DURATION):
    """Ground-frame speed of the jam pattern, m/s, and the number of jams.

    The pattern is the Fourier mode of speed around the ring with the largest mean amplitude
    over the final window: k jams spaced evenly put their weight in mode k, and once they do,
    the phase of mode 1 tracks only a decaying residue. Negative is upstream, against the
    direction of travel. Tracking the slowest car instead jumps between cars that tie for
    slowest; the mode's phase does not.
    """
    tail = [s for s in samples if s[0] > duration - FIT_WINDOW]
    n = max(range(len(MODES)), key=lambda i: sum(abs(s[4][i]) for s in tail))
    k = MODES[n]
    phase = [cmath.phase(tail[0][4][n])]
    for prev, cur in zip(tail, tail[1:]):
        step = (cmath.phase(cur[4][n]) - cmath.phase(prev[4][n]) + math.pi) % (2 * math.pi) - math.pi
        phase.append(phase[-1] + step)
    ts = [s[0] for s in tail]
    mt, mp = sum(ts) / len(ts), sum(phase) / len(phase)
    slope = sum((t - mt) * (p - mp) for t, p in zip(ts, phase)) / sum((t - mt) ** 2 for t in ts)
    return -slope * RING / (2 * math.pi * k), k


def run(cars, length, perturbation, params=None, seed=SEED, duration=DURATION):
    v_eq, samples, _ = simulate(cars, length, perturbation, params, seed, duration)
    tail = [s for s in samples if s[0] > duration - FIT_WINDOW]
    onset = next((s[0] for s in samples if s[3] < 0.5 * v_eq), None)
    kmh = lambda ms: round(ms * 3.6, 1)
    wave, jams = wave_speed(samples, duration)
    return {
        "cars": cars,
        "vehicle_length_m": length,
        "perturbation_m": perturbation,
        "equilibrium_speed_kmh": kmh(v_eq),
        "onset_s": None if onset is None else round(onset, 1),
        "mean_speed_kmh": kmh(sum(s[1] for s in tail) / len(tail)),
        "speed_sd_kmh": kmh(sum(s[2] for s in tail) / len(tail)),
        "min_speed_kmh": kmh(min(s[3] for s in tail)),
        "wave_speed_kmh": kmh(wave),
        "jams": jams,
        "max_speed_kmh": kmh(max(s[5] for s in tail)),
        "stopped_max": max(s[6] for s in tail),
    }


def refit():
    """Every grid set, 22 cars; the sets inside all four bands are rerun with 23 cars."""
    import itertools
    rows = []
    for v0, t, a, b, s0 in itertools.product(*REFIT_GRID.values()):
        row = run(22, LENGTH, PERTURBATION, (v0 / 3.6, t, a, b, s0))
        fits = all(lo <= row[k] <= hi for k, (lo, hi) in REFIT_BANDS.items())
        rows.append(({"v0_kmh": v0, "t_s": t, "a_ms2": a, "b_ms2": b, "s0_m": s0}, row, fits))
    fitting = [(p, r, run(23, LENGTH, PERTURBATION, (p["v0_kmh"] / 3.6, p["t_s"], p["a_ms2"],
                                                      p["b_ms2"], p["s0_m"])))
               for p, r, fits in rows if fits]
    return rows, fitting


def draws(cars, params=None, duration=DRAW_DURATION):
    """One run per seed; the runs grouped by jams and by the most cars stopped in the final window."""
    rows = [run(cars, LENGTH, PERTURBATION, params, seed, duration) for seed in DRAW_SEEDS]
    groups = {}
    for row in rows:
        groups.setdefault((row["jams"], row["stopped_max"]), []).append(row)
    return rows, dict(sorted(groups.items()))


def draw_lines(label, cars, params, duration, groups):
    lines = [f"  - run: {label}", f"    cars: {cars}", f"    duration_s: {duration:g}"]
    if params:
        lines.append("    params: " + ", ".join(f"{k}: {fmt(v)}" for k, v in params.items()).join("{}"))
    lines.append("    states:")
    for (jams, stopped), rows in groups.items():
        lines.append(f"      - jams: {jams}")
        lines.append(f"        stopped_max: {stopped}")
        lines.append(f"        draws: {len(rows)}")
        for key in ("mean_speed_kmh", "speed_sd_kmh", "min_speed_kmh", "max_speed_kmh",
                    "wave_speed_kmh", "onset_s"):
            values = [r[key] for r in rows if r[key] is not None]
            lines.append(f"        {key}: [{min(values)}, {max(values)}]" if values else f"        {key}: null")
    return lines


def delayed(params, tau, perturbation=PERTURBATION, duration=DURATION):
    """One 22-car ring run with delay tau; jams when it crashes or its speed spread exceeds 1 km/h."""
    v_eq, samples, crash = simulate(22, LENGTH, perturbation, params, SEED, duration, tau)
    if crash is not None:
        return {"tau_s": tau, "crash_s": round(crash, 2), "jams": True}
    tail = [s for s in samples if s[0] > duration - FIT_WINDOW]
    sd = sum(s[2] for s in tail) / len(tail) * 3.6
    return {"tau_s": tau, "speed_sd_kmh": round(sd, 1),
            "min_speed_kmh": round(min(s[3] for s in tail) * 3.6, 1),
            "max_speed_kmh": round(max(s[5] for s in tail) * 3.6, 1),
            "stopped_max": max(s[6] for s in tail), "jams": sd > 1.0}


def delay_threshold(params):
    """The smallest delay on the grid at which the ring jams, or None."""
    return next((tau for tau in DELAYS if delayed(params, tau)["jams"]), None)


def platoon(params, tau):
    """Treiber, Kesting and Helbing's §3.1 platoon: stable, oscillatory or crashed."""
    v0, t, a, b, s0 = params
    n, dt, v_lead = PLATOON["cars"], PLATOON["dt"], PLATOON["v_lead"]
    gap_eq = (s0 + v_lead * t) / math.sqrt(1 - (v_lead / v0) ** DELTA)
    x = [-i * (gap_eq + LENGTH) for i in range(n + 1)]
    v = [v_lead] * (n + 1)
    lag = int(tau / dt + 1e-9)
    beta = tau / dt - lag
    root_ab = 2 * math.sqrt(a * b)
    history, peak, end = [], 0.0, 0.0
    steps = round(PLATOON["duration"] / dt)
    for k in range(steps):
        now_t = k * dt
        gaps = [x[i - 1] - x[i] - LENGTH for i in range(1, n + 1)]
        if min(gaps) < 0:
            return {"tau_s": tau, "regime": "crash", "crash_s": round(now_t, 1)}
        history.append((gaps, v[1:], [v[i] - v[i - 1] for i in range(1, n + 1)]))
        if len(history) > lag + 2:
            history.pop(0)
        now = history[max(len(history) - 1 - lag, 0)]
        before = history[max(len(history) - 2 - lag, 0)]
        acc = []
        for i in range(n):
            gap, vi, dv = ((1 - beta) * now[q][i] + beta * before[q][i] for q in range(3))
            desired = s0 + max(0.0, vi * t + vi * dv / root_ab)
            acc.append(a * (1 - (vi / v0) ** DELTA - (desired / max(gap, 1e-3)) ** 2))
        if now_t >= PLATOON["brake_at"]:
            v[0] = max(PLATOON["v_end"], v[0] - PLATOON["decel"] * dt)
        x[0] += v[0] * dt
        for i in range(n):
            nv = max(0.0, v[i + 1] + acc[i] * dt)
            x[i + 1] += (v[i + 1] + nv) / 2 * dt
            v[i + 1] = nv
        largest = max(abs(q) for q in acc)
        peak = max(peak, largest)
        if now_t > PLATOON["duration"] - PLATOON["end_window"]:
            end = max(end, largest)
    regime = "stable" if peak < 2.0 and end < 0.01 else "oscillatory"
    return {"tau_s": tau, "regime": regime, "peak_acc": round(peak, 2)}


def platoon_thresholds(params):
    rows = [platoon(params, tau) for tau in PLATOON_DELAYS]
    stable = [r["tau_s"] for r in rows if r["regime"] == "stable"]
    first_unstable = next((r["tau_s"] for r in rows if r["regime"] != "stable"), None)
    first_crash = next((r["tau_s"] for r in rows if r["regime"] == "crash"), None)
    return {"stable_max_s": max(stable) if stable else None,
            "unstable_min_s": first_unstable, "crash_min_s": first_crash}


def require_nodes():
    graph = os.environ.get("YIDAM_GRAPH")
    if not graph:
        raise SystemExit("idm-ring: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    with open(graph, encoding="utf-8") as fh:
        text = fh.read()
    for node in ("model/intelligent-driver-model", "finding/sugiyama-2008-jam-without-bottleneck",
                 "finding/idm-urban-arterial-fit", "finding/idm-reaction-delay-ring"):
        if node not in text:
            raise SystemExit(f"idm-ring: {node} is not in the resolved corpus")


def fmt(value):
    return "null" if value is None else repr(value)


def main():
    require_nodes()
    table_i = [run(n, LENGTH, PERTURBATION) for n in CARS]
    sensitivity = [run(n, LENGTH, SENSITIVITY_PERTURBATION) for n in CARS]
    sensitivity += [run(n, l, PERTURBATION) for l in SENSITIVITY_LENGTHS for n in CARS]
    primary = table_i[0]
    refit_rows, fitting = refit()
    unstable = [r for _, r, _ in refit_rows if r["speed_sd_kmh"] > 1.0]
    draw_runs = [("table-i", n, None, DRAW_DURATION) for n in CARS]
    if fitting:
        draw_runs.append(("refit-first-fitting", 22, fitting[0][0], DURATION))
    draw_results = []
    for label, n, p, duration in draw_runs:
        params = p and (p["v0_kmh"] / 3.6, p["t_s"], p["a_ms2"], p["b_ms2"], p["s0_m"])
        draw_results.append((label, n, p, duration, draws(n, params, duration)))
    table_i_22 = draw_results[0][4][0]

    platoon_sets = [("tkh-2006", PLATOON_PARAMS), ("lankershim-pooled", LANKERSHIM)]
    platoon_results = [(label, platoon_thresholds(p)) for label, p in platoon_sets]
    ring_sets = [("table-i", (V0, T, A, B, S0)), ("lankershim-pooled", LANKERSHIM)]
    if fitting:
        f = fitting[0][0]
        ring_sets.insert(1, ("refit-first-fitting",
                             (f["v0_kmh"] / 3.6, f["t_s"], f["a_ms2"], f["b_ms2"], f["s0_m"])))
    ring_results = []
    for label, p in ring_sets:
        rows = [delayed(p, tau) for tau in DELAYS]
        first = next((r["tau_s"] for r in rows if r["jams"]), None)
        below = [r["tau_s"] for r in rows if not r["jams"] and (first is None or r["tau_s"] < first)]
        long_check = delayed(p, max(below), SENSITIVITY_PERTURBATION, DRAW_DURATION) if below else None
        by_b = [(b, delay_threshold(p[:3] + (b,) + p[4:])) for b in DELAY_B]
        ring_results.append((label, p, rows, first, long_check, by_b))
    ring_by_label = {r[0]: r for r in ring_results}
    stopping_22 = sum(r["stopped_max"] > 0 for r in table_i_22)
    one_jam_22 = sum(r["jams"] == 1 for r in table_i_22)

    lines = [
        "format_version: 1",
        "method:",
        "  calculator: .yidam/capabilities/idm-ring.py",
        "  rule: |",
        "    Intelligent Driver Model, Treiber, Hennecke and Helbing 2000 Table I parameters",
        f"    (v0 120 km/h, T {T} s, a {A} m/s², b {B} m/s², δ {DELTA}, s0 {S0} m, s1 0, length {LENGTH} m),",
        f"    on a single-lane ring of {RING:g} m with 22 or 23 cars (Sugiyama et al. 2008).",
        "    Each car starts at the model's uniform equilibrium speed for the ring's spacing, displaced",
        f"    by up to ±{PERTURBATION} m (seed {SEED}). Ballistic update, step {DT} s, for {DURATION:g} s.",
        f"    Over the final {FIT_WINDOW:g} s: mean speed, the mean across samples of the speed standard",
        "    deviation across cars, the lowest speed of any car, and the ground-frame speed of the jam",
        f"    pattern (negative is upstream): the Fourier mode of speed around the ring, of modes {list(MODES)},",
        "    with the largest mean amplitude, whose number is reported as jams. Onset is the first",
        "    sample in which any car is below half the equilibrium speed; it depends on the",
        "    perturbation, which the source does not give.",
        "signals:",
        "  - node: model/intelligent-driver-model",
    ]
    for key in ("equilibrium_speed_kmh", "onset_s", "mean_speed_kmh", "speed_sd_kmh",
                "min_speed_kmh", "wave_speed_kmh"):
        lines.append(f"    idm_ring_{key}: {fmt(primary[key])}")
    lines.append(f"    idm_ring_refit_sets_fitting: {len(fitting)}")
    lines.append(f"    idm_ring_draws: {len(table_i_22)}")
    lines.append(f"    idm_ring_draws_with_stopped_cars: {stopping_22}")
    lines.append(f"    idm_ring_draws_with_one_jam: {one_jam_22}")
    tkh, lank = platoon_results[0][1], platoon_results[1][1]
    lines.append("  - node: finding/idm-reaction-delay-ring")
    lines.append(f"    idm_ring_delay_platoon_stable_max_s: {fmt(tkh['stable_max_s'])}")
    lines.append(f"    idm_ring_delay_platoon_crash_min_s: {fmt(tkh['crash_min_s'])}")
    lines.append(f"    idm_ring_delay_lankershim_platoon_stable_max_s: {fmt(lank['stable_max_s'])}")
    for label, key in (("table-i", "table_i"), ("refit-first-fitting", "refit"),
                       ("lankershim-pooled", "lankershim")):
        if label in ring_by_label:
            r = ring_by_label[label]
            lines.append(f"    idm_ring_delay_{key}_jam_min_tau_s: {fmt(r[3])}")
            jam_b = [b for b, t in r[5] if t == 0.0]
            if jam_b:
                lines.append(f"    idm_ring_delay_{key}_jam_min_b_at_zero: {fmt(min(jam_b))}")
    for label, rows in (("table_i_runs", table_i), ("sensitivity_runs", sensitivity)):
        lines.append(f"{label}:")
        for row in rows:
            items = list(row.items())
            lines.append(f"  - {items[0][0]}: {fmt(items[0][1])}")
            lines.extend(f"    {k}: {fmt(v)}" for k, v in items[1:])
    lines += [
        "refit:",
        "  rule: |",
        "    Every combination of the grid below, 22 cars, length and perturbation as in the",
        "    Table I run. A set fits when all four figures lie inside their bands; max_speed_kmh",
        "    is the fastest car and stopped_max the most cars below 1 km/h in any sample, both",
        "    over the final window. Fitting sets are rerun with 23 cars. Unstable means a mean",
        "    speed standard deviation above 1 km/h; below it the perturbation died away and the",
        "    wave speed is not meaningful.",
        "  grid:",
    ]
    lines.extend(f"    {k}: {list(v)}" for k, v in REFIT_GRID.items())
    lines.append("  bands:")
    lines.extend(f"    {k}: {list(v)}" for k, v in REFIT_BANDS.items())
    lines += [
        f"  sets: {len(refit_rows)}",
        f"  sets_fitting: {len(fitting)}",
        f"  sets_unstable: {len(unstable)}",
        f"  unstable_wave_speed_kmh_range: [{min(r['wave_speed_kmh'] for r in unstable)}, "
        f"{max(r['wave_speed_kmh'] for r in unstable)}]",
        "  fitting_runs:",
    ]
    for params, row, row23 in fitting:
        lines.append("    - params: " + ", ".join(f"{k}: {fmt(v)}" for k, v in params.items()).join("{}"))
        lines.extend(f"      {k}: {fmt(row[k])}" for k in (
            "equilibrium_speed_kmh", "mean_speed_kmh", "speed_sd_kmh", "max_speed_kmh",
            "stopped_max", "wave_speed_kmh", "jams"))
        lines.append(f"      wave_speed_kmh_23_cars: {fmt(row23['wave_speed_kmh'])}")
        lines.append(f"      stopped_max_23_cars: {fmt(row23['stopped_max'])}")

    lines += [
        "draws:",
        "  rule: |",
        f"    Each run repeated over seeds {DRAW_SEEDS.start}–{DRAW_SEEDS.stop - 1} of the ±{PERTURBATION} m initial displacement,",
        f"    all else as above. The Table I runs last {DRAW_DURATION:g} s so that each draw settles; the",
        f"    refit set lasts {DURATION:g} s, as in the refit. Draws are grouped by jams and stopped_max, and each figure",
        "    is the range over the draws in the group, each draw's figure taken over its own final",
        "    window as above.",
        "  runs:",
    ]
    for label, n, p, duration, (_, groups) in draw_results:
        lines += draw_lines(label, n, p, duration, groups)

    lines += [
        "delay:",
        "  rule: |",
        "    Every car's gap, speed and approach rate are read τ earlier, interpolated linearly",
        "    between steps (Treiber, Kesting and Helbing 2006, Eq. 2); no anticipation. Platoon:",
        f"    their §3.1 protocol, {PLATOON['cars']} cars, lead at {PLATOON['v_lead']} m/s slowing at {PLATOON['decel']} m/s² to",
        f"    {PLATOON['v_end']} m/s from {PLATOON['brake_at']:g} s, to {PLATOON['duration']:g} s, step {PLATOON['dt']} s, cars starting at",
        "    equilibrium; stable means |acceleration| below 2 m/s² throughout and below 0.01 m/s²",
        f"    over the final {PLATOON['end_window']:g} s, crash a gap below zero, oscillatory anything else.",
        f"    τ from {PLATOON_DELAYS[0]} to {PLATOON_DELAYS[-1]} s in 0.05 s steps. Ring: 22 cars, length and",
        f"    perturbation as in the Table I run, {DURATION:g} s, τ from {DELAYS[0]} to {DELAYS[-1]} s in 0.05 s steps;",
        "    a run jams when a gap reaches zero or its mean speed standard deviation over the final",
        "    window exceeds 1 km/h. The τ just below the first jam is rerun for",
        f"    {DRAW_DURATION:g} s with a ±{SENSITIVITY_PERTURBATION} m perturbation. by_b replaces b and reports the first",
        "    jamming τ (null when none on the grid). The Lankershim set is the pooled fit's rounded",
        "    signals.",
        "  platoon:",
    ]
    for (label, result), (_, p) in zip(platoon_results, platoon_sets):
        lines.append(f"    - set: {label}")
        lines.append("      params: " + ", ".join(f"{k}: {fmt(v)}" for k, v in zip(
            ("v0_kmh", "t_s", "a_ms2", "b_ms2", "s0_m"), (round(p[0] * 3.6, 1),) + p[1:])).join("{}"))
        lines.extend(f"      {k}: {fmt(v)}" for k, v in result.items())
    lines.append("  ring:")
    for label, p, rows, first, long_check, by_b in ring_results:
        lines.append(f"    - set: {label}")
        lines.append("      params: " + ", ".join(f"{k}: {fmt(v)}" for k, v in zip(
            ("v0_kmh", "t_s", "a_ms2", "b_ms2", "s0_m"), (round(p[0] * 3.6, 1),) + p[1:])).join("{}"))
        lines.append(f"      equilibrium_speed_kmh: {round(equilibrium_speed(RING / 22 - LENGTH, p[0], p[1], p[4], DELTA) * 3.6, 1)}")
        lines.append(f"      jam_min_tau_s: {fmt(first)}")
        if long_check:
            lines.append("      long_check: " + ", ".join(f"{k}: {fmt(v)}" for k, v in long_check.items()).join("{}"))
        lines.append("      by_b: " + ", ".join(f"{fmt(b)}: {fmt(t)}" for b, t in by_b).join("{}"))
        lines.append("      runs:")
        for r in rows:
            lines.append("        - " + ", ".join(f"{k}: {fmt(v)}" for k, v in r.items()).join("{}"))

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "idm-ring.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
