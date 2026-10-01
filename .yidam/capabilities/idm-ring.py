"""idm-ring: the Intelligent Driver Model on Sugiyama et al.'s ring, with Table I parameters.

Asks whether the freeway parameters of Treiber, Hennecke and Helbing (2000, Table I) reproduce
the ring experiment of Sugiyama et al. (2008): 22 or 23 cars on a single-lane 230 m ring.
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


def equilibrium_speed(gap, v0, t, s0, delta):
    lo, hi = 0.0, v0
    for _ in range(80):
        mid = (lo + hi) / 2
        if 1 - (mid / v0) ** delta - ((s0 + mid * t) / gap) ** 2 > 0:
            lo = mid
        else:
            hi = mid
    return lo


def simulate(cars, length, perturbation):
    spacing = RING / cars
    v_eq = equilibrium_speed(spacing - length, V0, T, S0, DELTA)
    rng = random.Random(SEED)
    x = [i * spacing + rng.uniform(-perturbation, perturbation) for i in range(cars)]
    v = [v_eq] * cars
    root_ab = 2 * math.sqrt(A * B)
    every = round(SAMPLE / DT)
    samples = []  # (t, mean, sd, min, first-mode phase)
    for k in range(1, round(DURATION / DT) + 1):
        acc = []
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
            mode = sum(v[i] * cmath.exp(-2j * math.pi * x[i] / RING) for i in range(cars))
            samples.append((k * DT, mean, sd, min(v), cmath.phase(mode)))
    return v_eq, samples


def wave_speed(samples):
    """Ground-frame speed of the first Fourier mode of speed around the ring, m/s.

    Negative is upstream, against the direction of travel. Tracking the slowest car instead
    jumps between cars that tie for slowest; the mode's phase does not.
    """
    tail = [s for s in samples if s[0] > DURATION - FIT_WINDOW]
    phase = [tail[0][4]]
    for prev, cur in zip(tail, tail[1:]):
        step = (cur[4] - prev[4] + math.pi) % (2 * math.pi) - math.pi
        phase.append(phase[-1] + step)
    ts = [s[0] for s in tail]
    mt, mp = sum(ts) / len(ts), sum(phase) / len(phase)
    slope = sum((t - mt) * (p - mp) for t, p in zip(ts, phase)) / sum((t - mt) ** 2 for t in ts)
    return -slope * RING / (2 * math.pi)


def run(cars, length, perturbation):
    v_eq, samples = simulate(cars, length, perturbation)
    tail = [s for s in samples if s[0] > DURATION - FIT_WINDOW]
    onset = next((s[0] for s in samples if s[3] < 0.5 * v_eq), None)
    kmh = lambda ms: round(ms * 3.6, 1)
    return {
        "cars": cars,
        "vehicle_length_m": length,
        "perturbation_m": perturbation,
        "equilibrium_speed_kmh": kmh(v_eq),
        "onset_s": None if onset is None else round(onset, 1),
        "mean_speed_kmh": kmh(sum(s[1] for s in tail) / len(tail)),
        "speed_sd_kmh": kmh(sum(s[2] for s in tail) / len(tail)),
        "min_speed_kmh": kmh(min(s[3] for s in tail)),
        "wave_speed_kmh": kmh(wave_speed(samples)),
    }


def require_nodes():
    graph = os.environ.get("YIDAM_GRAPH")
    if not graph:
        raise SystemExit("idm-ring: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    with open(graph, encoding="utf-8") as fh:
        text = fh.read()
    for node in ("model/intelligent-driver-model", "finding/sugiyama-2008-jam-without-bottleneck"):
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
        "    deviation across cars, the lowest speed of any car, and the ground-frame speed of the",
        "    first Fourier mode of speed around the ring (negative is upstream). Onset is the first",
        "    sample in which any car is below half the equilibrium speed; it depends on the",
        "    perturbation, which the source does not give.",
        "signals:",
        "  - node: model/intelligent-driver-model",
    ]
    for key in ("equilibrium_speed_kmh", "onset_s", "mean_speed_kmh", "speed_sd_kmh",
                "min_speed_kmh", "wave_speed_kmh"):
        lines.append(f"    idm_ring_{key}: {fmt(primary[key])}")
    for label, rows in (("table_i_runs", table_i), ("sensitivity_runs", sensitivity)):
        lines.append(f"{label}:")
        for row in rows:
            items = list(row.items())
            lines.append(f"  - {items[0][0]}: {fmt(items[0][1])}")
            lines.extend(f"    {k}: {fmt(v)}" for k, v in items[1:])

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "idm-ring.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
