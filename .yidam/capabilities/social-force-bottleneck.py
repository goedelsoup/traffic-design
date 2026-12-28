"""social-force-bottleneck: the 1995 social force model at the bottlenecks Jülich measured.

Asks whether Helbing and Molnár's 1995 model, with the parameters they printed, reproduces the
flows of two laboratory experiments: Rotunde 2005 (60 people, 0.8-1.2 m) and Caserne 2006
(about 175 people, 0.9-2.5 m). Run with the ellipse step the paper prints, 2 s, and with 0.4 s,
which gives an ellipse "of the order of the step width", as the paper describes it.
Writes one signal table to $YIDAM_OUT/.yidam/computed/social-force-bottleneck.yml. Standard
library only; seeded. Runs on every core but one, for about two minutes.

The parameters are carried here, each with the node that states it. The measured flows are read
from .yidam/computed/ped-dynamics-archive.yml's sources by hand and carried here too, with the
catalog entry that tabulates them.
"""

import math
import multiprocessing
import os
import random

# Helbing and Molnár 1995 §IV (parameter/social-force-model-*-1995.yml).
V0_MEAN, V0_SD = 1.34, 0.26   # desired speed, m/s, normal
VMAX_RATIO = 1.3              # v^max / v⁰
TAU = 0.5                     # relaxation time, s
V_REP, SIGMA = 2.1, 0.3       # pedestrian repulsion, m²/s² and m
U0, R = 10.0, 0.2             # border repulsion, m²/s² and m
COS_PHI = math.cos(math.radians(100))  # half the 200° angle of sight
C = 0.5                       # weight outside it
PRINTED_STEP = 2.0            # Δt in eq. 4, s

# Not from the paper; each is a choice of this calculator.
STEP_WIDTH_STEP = 0.4         # Δt giving about half a metre at 1.34 m/s, s; Kreiss 2021's code uses it
DT = 0.02                     # integration step, s
CUTOFF = 8 * SIGMA            # pushes with b beyond this are under 0.003 m/s² and are skipped
SPEED_FLOOR = 0.3             # lowest desired speed drawn, m/s
BEYOND = 3.0                  # walkers leave the run this far past the exit, m
READINGS = ("desired", "motion")  # which way the ellipse points; see the rule below

# The two set-ups: passage length, half-width of the approach, distance back and density of the
# crowd at the start, measuring line, and people (catalog/juelich-2005-*, juelich-2006-*, and
# liao-2016-steady-state-bottleneck). Widths map to the measured specific flow J / b, 1/(m s).
SETUPS = {
    "rotunde": {"length": 2.8, "half": 1.9, "back": 3.0, "density": 3.3, "line": 1.4, "people": 60,
                "duration": 100.0,
                "measured": {0.8: 1.607, 0.9: 1.859, 1.0: 1.897, 1.1: 1.923, 1.2: 1.970}},
    "caserne": {"length": 4.0, "half": 3.5, "back": 4.0, "density": 2.6, "line": 2.0, "people": 175,
                "duration": 150.0,
                "measured": {0.9: 1.729, 1.2: 1.895, 1.6: 1.694, 2.0: 1.703, 2.5: 1.937}},
}
ROTUNDE_SEEDS = (1, 2, 3, 4)
CASERNE_SEEDS = (1,)
BORDER_SCAN = (5.0, 3.0, 1.0)     # U⁰ in place of 10, at Δt 0.4 s
LONE_WIDTHS = tuple(round(0.6 + 0.05 * i, 2) for i in range(13))   # 0.60-1.20 m
LANES = {"length": 25.0, "width": 10.0, "people": 76, "duration": 60.0, "from": 30.0,
         "steps": (0.0, 0.2, 0.4, 1.0, 2.0), "seeds": (1, 2, 3)}   # 0.3 per m², as Fig. 3


def push(rx, ry, sx, sy, s):
    """eq. 3-4 and 13: minus the gradient of V⁰ exp(-b/σ) at r from a walker whose ellipse spans s."""
    r = math.sqrt(rx * rx + ry * ry) or 1e-6
    px, py = rx - sx, ry - sy
    p = math.sqrt(px * px + py * py) or 1e-6
    q = (r + p) * (r + p) - s * s
    if q > 4 * CUTOFF * CUTOFF:
        return None
    b = 0.5 * math.sqrt(q) if q > 1e-12 else 5e-7
    m = V_REP / SIGMA * math.exp(-b / SIGMA) * (r + p) / (4 * b)
    return m * (rx / r + px / p), m * (ry / r + py / p)


def border(x, y, half, opening, length, u0):
    """eq. 5 and 13, summed over the two borders, each acting from its nearest piece."""
    fx = fy = 0.0
    for side in (-1, 1):
        best = None
        for ax, ay, bx, by in ((side * half, -60.0, side * half, 0.0),
                               (side * half, 0.0, side * opening, 0.0),
                               (side * opening, 0.0, side * opening, length)):
            ux, uy = bx - ax, by - ay
            t = ((x - ax) * ux + (y - ay) * uy) / (ux * ux + uy * uy)
            t = 0.0 if t < 0 else 1.0 if t > 1 else t
            qx, qy = x - ax - t * ux, y - ay - t * uy
            d = math.sqrt(qx * qx + qy * qy)
            if best is None or d < best[0]:
                best = (d, qx, qy)
        d = max(best[0], 1e-9)
        m = u0 / R * math.exp(-d / R) / d
        fx += m * best[1]
        fy += m * best[2]
    return fx, fy


def pedestrian_forces(x, y, vx, vy, ex, ey, step, reading, wrap=None):
    """Sum over the others of w(e, -f) f for every walker."""
    n = len(x)
    out = [[0.0, 0.0] for _ in range(n)]
    for j in range(n):
        speed = math.sqrt(vx[j] * vx[j] + vy[j] * vy[j])
        s = speed * step
        if reading == "motion" and speed > 1e-9:
            sx, sy = vx[j] * step, vy[j] * step
        else:
            sx, sy = s * ex[j], s * ey[j]
        reach = s + CUTOFF
        xj, yj = x[j], y[j]
        for i in range(n):
            if i == j:
                continue
            rx, ry = x[i] - xj, y[i] - yj
            if wrap:
                rx -= wrap * round(rx / wrap)
            if rx > reach or rx < -reach or ry > reach or ry < -reach:
                continue
            f = push(rx, ry, sx, sy, s)
            if f is None:
                continue
            fx, fy = f
            w = 1.0 if -(ex[i] * fx + ey[i] * fy) >= COS_PHI * math.sqrt(fx * fx + fy * fy) else C
            out[i][0] += w * fx
            out[i][1] += w * fy
    return out


def desired_speed(rng):
    return max(SPEED_FLOOR, rng.gauss(V0_MEAN, V0_SD))


def bottleneck(setup, width, step, reading, seed, u0=U0, lone=False):
    """One run: walkers head for the nearest point of the opening, then of the exit."""
    g = SETUPS[setup]
    rng = random.Random(seed)
    opening, half, length = width / 2, g["half"], g["length"]
    if lone:
        x, y, v0 = [0.0], [-g["back"]], [V0_MEAN]
    else:
        gap = 1 / math.sqrt(g["density"])
        cols = int(2 * half / gap)
        ax = 2 * half / cols
        ay = 1 / (g["density"] * ax)
        x, y, v0 = [], [], []
        for i in range(g["people"]):
            x.append(-half + ax * (i % cols + 0.5) + ax * rng.uniform(-0.2, 0.2))
            y.append(-g["back"] - ay * (i // cols + 0.5) + ay * rng.uniform(-0.2, 0.2))
            v0.append(desired_speed(rng))
    n = len(x)
    wx, wy, vx, vy = [0.0] * n, [0.0] * n, [0.0] * n, [0.0] * n
    crossings, clamps, t = [], 0, 0.0
    for _ in range(round(g["duration"] / DT)):
        if not x:
            break
        t += DT
        n = len(x)
        ex, ey = [0.0] * n, [1.0] * n
        for i in range(n):
            if y[i] < 0:
                dx = max(-opening, min(opening, x[i])) - x[i]
                d = math.sqrt(dx * dx + y[i] * y[i])
                if d > 1e-9:
                    ex[i], ey[i] = dx / d, -y[i] / d
        forces = pedestrian_forces(x, y, vx, vy, ex, ey, step, reading)
        gone = []
        for i in range(n):
            bx, by = border(x[i], y[i], half, opening, length, u0)
            wx[i] += DT * ((v0[i] * ex[i] - vx[i]) / TAU + forces[i][0] + bx)
            wy[i] += DT * ((v0[i] * ey[i] - vy[i]) / TAU + forces[i][1] + by)
            w = math.sqrt(wx[i] ** 2 + wy[i] ** 2)
            cap = VMAX_RATIO * v0[i]
            h = cap / w if w > cap else 1.0
            vx[i], vy[i] = wx[i] * h, wy[i] * h
            ox, oy = x[i], y[i]
            nx, ny = ox + vx[i] * DT, oy + vy[i] * DT
            # The paper has no rule that stops a walker crossing a border; this one does, and
            # the output counts how often it was needed.
            if oy < 0:
                if ny >= 0 and abs(nx) >= opening:
                    ny, wy[i], vy[i] = -1e-6, 0.0, 0.0
                    clamps += 1
                if abs(nx) > half:
                    nx, wx[i], vx[i] = math.copysign(half - 1e-6, nx), 0.0, 0.0
                    clamps += 1
            elif oy <= length and abs(nx) >= opening:
                nx, wx[i], vx[i] = math.copysign(opening - 1e-6, nx), 0.0, 0.0
                clamps += 1
            x[i], y[i] = nx, ny
            if oy < g["line"] <= ny:
                crossings.append((t, i))
            if ny > length + BEYOND:
                gone.append(i)
        for i in reversed(gone):
            for a in (x, y, v0, wx, wy, vx, vy):
                a.pop(i)
    return sorted(c[0] for c in crossings), clamps


def flows(times, width):
    """J / b as the archive's tables have it: N / Δt, and (n - 1) / Δt over the middle 80%."""
    n = len(times)
    whole = n / (times[-1] - times[0]) / width if n > 1 else 0.0
    lo, hi = int(n * 0.1), int(n * 0.9)
    middle = (hi - 1 - lo) / (times[hi - 1] - times[lo]) / width if n >= 10 else None
    return whole, middle


def lane_order(y, ex):
    """Mean over walkers of ((same - other) / (same + other))² among those within 0.5 m sideways."""
    total = 0.0
    for i in range(len(y)):
        signs = [ex[i] * ex[j] for j in range(len(y)) if j != i and abs(y[i] - y[j]) < 0.5]
        if signs:
            total += (sum(signs) / len(signs)) ** 2
    return total / len(y)


def lanes(step, seed):
    """Two-way flow on the paper's 10 m walkway, periodic along it.

    Returns the lane order, the order with the same walkers' directions shuffled, which is what
    no sorting looks like at these positions, and the closest approach."""
    rng = random.Random(seed)
    n, length, width = LANES["people"], LANES["length"], LANES["width"]
    x = [rng.uniform(0, length) for _ in range(n)]
    y = [rng.uniform(0.5, width - 0.5) for _ in range(n)]
    ex, ey = [1.0 if i % 2 else -1.0 for i in range(n)], [0.0] * n
    v0 = [desired_speed(rng) for _ in range(n)]
    vx, vy = [v * e for v, e in zip(v0, ex)], [0.0] * n
    wx, wy = vx[:], vy[:]
    order, mixed, closest = [], [], 99.0
    shuffled = ex[:]
    for k in range(1, round(LANES["duration"] / DT) + 1):
        forces = pedestrian_forces(x, y, vx, vy, ex, ey, step, "desired", length)
        for i in range(n):
            wall = U0 / R * (math.exp(-y[i] / R) - math.exp(-(width - y[i]) / R))
            wx[i] += DT * ((v0[i] * ex[i] - vx[i]) / TAU + forces[i][0])
            wy[i] += DT * (-vy[i] / TAU + forces[i][1] + wall)
            w = math.sqrt(wx[i] ** 2 + wy[i] ** 2)
            h = min(1.0, VMAX_RATIO * v0[i] / w) if w else 1.0
            vx[i], vy[i] = wx[i] * h, wy[i] * h
            x[i] = (x[i] + vx[i] * DT) % length
            y[i] += vy[i] * DT
        if k * DT >= LANES["from"] and k % 50 == 0:
            for i in range(n):
                for j in range(i):
                    rx = x[i] - x[j]
                    rx -= length * round(rx / length)
                    closest = min(closest, math.hypot(rx, y[i] - y[j]))
            order.append(lane_order(y, ex))
            rng.shuffle(shuffled)
            mixed.append(lane_order(y, shuffled))
    return mean(order), mean(mixed), closest


def job(spec):
    kind, args = spec
    if kind == "lanes":
        return spec, lanes(*args)
    return spec, bottleneck(*args)


def threshold():
    """The width at which two borders' push on the centre line just equals the drive of a mean walker."""
    def worst(b):
        peak = 0.0
        for i in range(1, 2000):
            y = i / 1000
            d = math.hypot(b / 2, y)
            peak = max(peak, 2 * U0 / R * math.exp(-d / R) * y / d)
        return peak
    lo, hi = 0.2, 2.0
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if worst(mid) > V0_MEAN / TAU else (lo, mid)
    return hi, worst(0.8)


def fmt(v, digits=3):
    return "null" if v is None else f"{round(v, digits):g}"


def mean(values):
    return sum(values) / len(values)


def require_nodes():
    graph = os.environ.get("YIDAM_GRAPH")
    if not graph:
        raise SystemExit("social-force-bottleneck: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    with open(graph, encoding="utf-8") as fh:
        text = fh.read()
    for node in ("parameter/social-force-model-ellipse-step-1995",
                 "finding/bottleneck-specific-flow-experiments", "finding/bottleneck-flow-wide-exits"):
        if node not in text:
            raise SystemExit(f"social-force-bottleneck: {node} is not in the resolved corpus")


def main():
    require_nodes()
    specs = [("run", ("caserne", b, STEP_WIDTH_STEP, "desired", s))
             for b in SETUPS["caserne"]["measured"] for s in CASERNE_SEEDS]
    specs += [("run", ("rotunde", b, step, reading, s)) for step in (STEP_WIDTH_STEP, PRINTED_STEP)
              for reading in READINGS for b in SETUPS["rotunde"]["measured"] for s in ROTUNDE_SEEDS]
    specs += [("run", ("rotunde", b, STEP_WIDTH_STEP, "desired", s, u)) for u in BORDER_SCAN
              for b in (0.8, 1.0, 1.2) for s in ROTUNDE_SEEDS[:2]]
    specs += [("run", ("rotunde", b, PRINTED_STEP, "desired", 1, U0, True)) for b in LONE_WIDTHS]
    specs += [("lanes", (step, s)) for step in LANES["steps"] for s in LANES["seeds"]]
    with multiprocessing.Pool(max(1, multiprocessing.cpu_count() - 1)) as pool:
        done = dict(pool.imap_unordered(job, specs, chunksize=1))

    def row(setup, b, step, reading, seeds, *more):
        got = [done[("run", (setup, b, step, reading, s) + more)] for s in seeds]
        both = [flows(times, b) for times, _ in got]
        middles = [m for _, m in both if m is not None]
        return {"passed": mean([len(t) for t, _ in got]), "whole": mean([w for w, _ in both]),
                "whole_min": min(w for w, _ in both), "whole_max": max(w for w, _ in both),
                "middle": mean(middles) if len(middles) == len(both) else None,
                "clamps": sum(c for _, c in got)}

    table = []
    for step in (PRINTED_STEP, STEP_WIDTH_STEP):
        for reading in READINGS:
            table.append(("rotunde", step, reading, [
                (b, m, row("rotunde", b, step, reading, ROTUNDE_SEEDS))
                for b, m in SETUPS["rotunde"]["measured"].items()]))
    table.append(("caserne", STEP_WIDTH_STEP, "desired", [
        (b, m, row("caserne", b, STEP_WIDTH_STEP, "desired", CASERNE_SEEDS))
        for b, m in SETUPS["caserne"]["measured"].items()]))
    lane_rows = []
    for step in LANES["steps"]:
        got = [done[("lanes", (step, s))] for s in LANES["seeds"]]
        lane_rows.append((step, mean([g[0] for g in got]), mean([g[1] for g in got]), min(g[2] for g in got)))
    passes = [b for b in LONE_WIDTHS if done[("run", ("rotunde", b, PRINTED_STEP, "desired", 1, U0, True))][0]]
    static, peak = threshold()

    printed_desired, printed_motion, short_desired, short_motion, caserne = (t[3] for t in table)
    most = lambda rows, key: max(r[key] for _, _, r in rows)
    least = lambda rows, key: min(r[key] for _, _, r in rows)
    # Least squares of the caserne's middle flow, persons/s, on width: J = slope (b - offset).
    bs, js = [b for b, _, _ in caserne], [r["middle"] * b for b, _, r in caserne]
    slope = sum((b - mean(bs)) * (j - mean(js)) for b, j in zip(bs, js)) / sum((b - mean(bs)) ** 2 for b in bs)
    offset = mean(bs) - mean(js) / slope
    ratio = [r["whole"] / m for rows in (short_desired, short_motion) for _, m, r in rows]
    lines = [
        "format_version: 1",
        "method:",
        "  calculator: .yidam/capabilities/social-force-bottleneck.py",
        "  rule: |",
        "    Helbing and Molnár 1995, eqs. 1-13 with the parameters of §IV: no attraction and no",
        "    fluctuations, as in the paper. Walkers stand at rest at the experiment's starting density",
        "    and distance, on a jittered lattice, then head for the nearest point of the opening. The",
        "    approach's side walls are extended back without end. The two borders are the walls left and",
        "    right of the opening; each acts from its nearest piece. Reading desired points the ellipse",
        "    of eq. 4 along the desired direction, as its symbols say; reading motion points it along the",
        "    velocity, as the sentence before it says. Step 2 s is printed in the paper; 0.4 s is not.",
        f"    Semi-implicit Euler, step {DT} s, to {SETUPS['rotunde']['duration']:g} s (rotunde) or {SETUPS['caserne']['duration']:g} s (caserne).",
        "    A walker about to cross a border is stopped at it, which the paper has no rule for;",
        "    border_stops counts it over all seeds. specific_flow is N / Δt over the first to last",
        "    crossing of the measuring line, over the width; the middle is (n - 1) / Δt over the middle",
        "    80% of crossings, null when a seed passed fewer than ten. Both count only those who passed.",
        "    Measured flows are the archive's (.yidam/computed/ped-dynamics-archive.yml), N / Δt.",
        "    Lane order is the mean over walkers of ((same - other) / (same + other))² among those",
        "    within 0.5 m to either side on a 10 m two-way walkway at 0.3 per m²; 1 is fully sorted and",
        "    shuffled is the same positions with directions dealt at random. The caserne's flow per",
        "    added metre and the width taken by borders are the slope and offset of the middle flow,",
        "    J = slope (b - offset), least squares over its five widths.",
        "signals:",
        "  - node: finding/social-force-1995-bottleneck-simulation",
        f"    sfb_printed_step_desired_passed_max: {fmt(most(printed_desired, 'passed'), 1)}",
        f"    sfb_printed_step_motion_specific_flow_min: {fmt(least(printed_motion, 'whole'), 2)}",
        f"    sfb_printed_step_motion_specific_flow_max: {fmt(most(printed_motion, 'whole'), 2)}",
        f"    sfb_step_width_specific_flow_min: {fmt(min(least(short_desired, 'whole'), least(short_motion, 'whole')), 2)}",
        f"    sfb_step_width_specific_flow_max: {fmt(max(most(short_desired, 'whole'), most(short_motion, 'whole')), 2)}",
        f"    sfb_step_width_ratio_to_measured_min: {fmt(min(ratio), 2)}",
        f"    sfb_step_width_ratio_to_measured_max: {fmt(max(ratio), 2)}",
        f"    sfb_step_width_ratio_to_measured_mean: {fmt(mean(ratio), 2)}",
        f"    sfb_lone_walker_static_threshold_m: {fmt(static, 2)}",
        f"    sfb_lone_walker_first_width_passed_m: {fmt(min(passes) if passes else None, 2)}",
        f"    sfb_lane_order_printed_step: {fmt(lane_rows[-1][1], 2)}",
        f"    sfb_lane_order_step_width: {fmt(dict((s, o) for s, o, _, _ in lane_rows)[STEP_WIDTH_STEP], 2)}",
        f"    sfb_lane_order_mixed: {fmt(mean([m for _, _, m, _ in lane_rows]), 2)}",
        f"    sfb_caserne_flow_per_added_metre: {fmt(slope, 2)}",
        f"    sfb_caserne_width_taken_by_borders_m: {fmt(offset, 2)}",
        "runs:",
    ]
    for setup, step, reading, rows in table:
        lines += [f"  - setup: {setup}", f"    people: {SETUPS[setup]['people']}", f"    ellipse_step_s: {step:g}",
                  f"    ellipse_points: {reading}",
                  f"    seeds: {len(ROTUNDE_SEEDS if setup == 'rotunde' else CASERNE_SEEDS)}", "    widths:"]
        for b, m, r in rows:
            lines.append(f"      - {{width_m: {b}, measured: {m}, passed: {fmt(r['passed'], 1)}, "
                         f"specific_flow: {fmt(r['whole'], 2)}, seeds_min: {fmt(r['whole_min'], 2)}, "
                         f"seeds_max: {fmt(r['whole_max'], 2)}, middle_80: {fmt(r['middle'], 2)}, "
                         f"border_stops: {r['clamps']}}}")
    lines.append("border_strength:  # U⁰ in place of 10 m²/s², rotunde, step 0.4 s, desired, two seeds")
    for u in BORDER_SCAN:
        for b in (0.8, 1.0, 1.2):
            r = row("rotunde", b, STEP_WIDTH_STEP, "desired", ROTUNDE_SEEDS[:2], u)
            lines.append(f"  - {{u0: {u:g}, width_m: {b}, measured: {SETUPS['rotunde']['measured'][b]}, passed: {fmt(r['passed'], 1)}, "
                         f"specific_flow: {fmt(r['whole'], 2)}, middle_80: {fmt(r['middle'], 2)}}}")
    lines += ["lone_walker:  # one walker at 1.34 m/s, starting on the centre line 3 m back",
              f"  drive_m_s2: {fmt(V0_MEAN / TAU, 2)}",
              f"  peak_border_push_at_0_8_m: {fmt(peak, 2)}",
              f"  static_threshold_m: {fmt(static, 2)}",
              f"  widths_passed: [{', '.join(str(b) for b in passes)}]",
              f"  widths_tried: [{', '.join(str(b) for b in LONE_WIDTHS)}]",
              "lane_formation:  # the paper's own result, three seeds, the second 30 s of 60"]
    lines += [f"  - {{ellipse_step_s: {s:g}, lane_order: {fmt(o, 2)}, shuffled: {fmt(m, 2)}, closest_approach_m: {fmt(c, 2)}}}"
              for s, o, m, c in lane_rows]
    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "social-force-bottleneck.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
