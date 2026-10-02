"""egress-time: clearance time = load / (specific flow × effective width) at the bottleneck.

Once a queue stands at the bottleneck, the whole load leaves at the bottleneck's capacity, so
the time to clear it is the load over specific flow times effective width. The specific flow is
the uncertain term: the corpus holds laboratory, handbook, code and simulation values that
differ by more than a factor of two. This tabulates clearance time under each, and recomputes
the egress arithmetic the corpus states in prose. Writes one signal table to
$YIDAM_OUT/.yidam/computed/egress-time.yml. Standard library only.

The constants are carried here rather than read from the corpus because the nodes hold them as
prose; each one names the node and source that states it. The script still reads those nodes,
so that editing one makes the step stale, and refuses to run if one is missing.
"""

import os

# Specific flow, persons per metre of effective width per second.
SPECIFIC_FLOWS = {
    # Seyfried et al. 2009, slope of the "1.9 b" line, level laboratory bottleneck
    # (finding/bottleneck-specific-flow-experiments).
    "seyfried_lab": 1.90,
    # Handbook capacities at 1.0 m in Seyfried's Table 1, 0.78–1.60 s⁻¹ (same finding).
    "handbook_low": 0.78,
    "handbook_high": 1.60,
    # Approved Document B §3.18: 200 people per metre of stair leave in 2.5 minutes
    # (design-standard/adb-volume-2-escape-route-and-exit-width).
    "adb_stair": 200 / 150,
    # SFPE stair relation Favg = 1.26D − 0.33D², its peak, read as per metre; the unit is [open]
    # (flow-phenomenon/stair-bottleneck-flow).
    "sfpe_stair_peak": 1.26 ** 2 / (4 * 0.33),
    # Helbing et al. 2000 calibration, 0.73 persons/s through a 1 m door, read as per metre
    # (finding/helbing-2000-exit-clogging-simulation).
    "helbing_calibration": 0.73,
}

# Ren et al. 2019, older volunteers aged 52–81 through openings under 1.2 m: J = 2.18b − 0.30
# persons/s (scenario/older-day-centre-group-leaving-by-one-door). An absolute flow, not per metre.
REN_SLOPE, REN_INTERCEPT = 2.18, -0.30
# Extra time per passage for older walkers against a young group at 0.7 and 0.8 m (Ren §3.2).
REN_AGE_COST_S = (0.13, 0.19)

# Approved Document B Table 2.3 exit widths (mm) by maximum occupants, and 5 mm per person above.
ADB_STEPS = ((60, 750), (110, 850), (220, 1050))
ADB_MM_PER_PERSON = 5

# NIST TN 1839 eq. (16): Fave = 0.42 (Ptotal / Dexit)^(1/3) persons/s for the middle 90 %
# (model/nist-tn-1839-stair-exit-flow-correlation).
NIST_COEFF = 0.42
NIST_T_COEFF_STATED = 2.4

# Illustrative platform load, persons (demand-profile/evacuation-surge), and the station
# scenario's 2 m of stair effective width (scenario/station-platform-evacuation).
PLATFORM_LOAD = 2000
PLATFORM_WIDTH = 2.0

NODES = (
    "mechanism/egress-width-bottleneck",
    "finding/bottleneck-specific-flow-experiments",
    "finding/helbing-2000-exit-clogging-simulation",
    "design-standard/adb-volume-2-escape-route-and-exit-width",
    "design-parameter/stair-effective-width",
    "flow-phenomenon/stair-bottleneck-flow",
    "model/nist-tn-1839-stair-exit-flow-correlation",
    "demand-profile/evacuation-surge",
    "scenario/station-platform-evacuation",
    "scenario/older-day-centre-group-leaving-by-one-door",
)

# Effective widths tabulated, m. A choice of this calculator; the stair node's range is 0.75–4.
WIDTHS_M = (0.75, 1.0, 1.5, 2.0, 3.0, 4.0)


def clearance(load, flow, width):
    return load / (flow * width)


def ren_flow(width):
    return REN_SLOPE * width + REN_INTERCEPT


def check(node, claim, stated, computed, unit, tolerance, note=None):
    row = {
        "node": node,
        "claim": claim,
        "stated": stated,
        "computed": round(computed, 2),
        "unit": unit,
        "difference": round(computed - stated, 2) + 0.0,
        "tolerance": tolerance,
        "agrees": abs(computed - stated) <= tolerance,
    }
    if note:
        row["note"] = note
    return row


def checks():
    f = SPECIFIC_FLOWS
    rows = []
    station = "scenario/station-platform-evacuation"
    lab = clearance(PLATFORM_LOAD, f["seyfried_lab"], PLATFORM_WIDTH)
    sim = clearance(PLATFORM_LOAD, f["helbing_calibration"], PLATFORM_WIDTH)
    rows.append(check(station, "2,000 persons through 2 m at 1.9 per metre per second: about 526 s",
                      526, lab, "s", 1))
    rows.append(check(station, "at the SFPE peak of about 1.2 per metre: about 833 s",
                      833, clearance(PLATFORM_LOAD, 1.2, PLATFORM_WIDTH), "s", 1,
                      "the stated figure uses the rounded 1.2; the unrounded peak 1.203 gives 831 s"))
    rows.append(check(station, "at Helbing's 0.73 per metre: about 1,370 s", 1370, sim, "s", 5))
    rows.append(check(station, "that is 2.6 times the 526 s", 2.6, sim / lab, "ratio", 0.05))

    sfpe = "flow-phenomenon/stair-bottleneck-flow"
    rows.append(check(sfpe, "SFPE Favg = 1.26D − 0.33D² peaks at about 1.20", 1.20,
                      f["sfpe_stair_peak"], "persons/m/s", 0.01))
    rows.append(check(sfpe, "the peak is at D ≈ 1.91", 1.91, 1.26 / (2 * 0.33), "persons/m²", 0.01))

    adb = "design-standard/adb-volume-2-escape-route-and-exit-width"
    rows.append(check(adb, "200 people per metre in 2.5 minutes is about 1.33 per metre per second",
                      1.33, f["adb_stair"], "persons/m/s", 0.01))
    rows.append(check(adb, "above 220 people, 5 mm per person also gives 200 people per metre",
                      200, 1000 / ADB_MM_PER_PERSON, "persons/m", 0))
    mech = "mechanism/egress-width-bottleneck"
    (p1, w1), (p2, w2), (p3, w3) = ADB_STEPS
    rows.append(check(mech, "Table 2.3's first step adds 100 mm for 50 more people",
                      2.0, (w2 - w1) / (p2 - p1), "mm/person", 0))
    rows.append(check(mech, "the second adds 200 mm for 110 more", 1.82,
                      (w3 - w2) / (p3 - p2), "mm/person", 0.005))

    seyfried = "finding/bottleneck-specific-flow-experiments"
    rows.append(check(seyfried, "handbook 1.60 at 1.0 m is about 16% below the 1.90 measured", 16,
                      100 * (1 - f["handbook_high"] / f["seyfried_lab"]), "%", 0.5))
    rows.append(check(seyfried, "handbook 0.78 at 1.0 m is about 59% below the 1.90 measured", 59,
                      100 * (1 - f["handbook_low"] / f["seyfried_lab"]), "%", 0.5))
    rows.append(check(seyfried, "the choice of value changes a predicted evacuation time by up to a factor of about two",
                      2.0, f["seyfried_lab"] / f["handbook_low"], "ratio", 0.25,
                      "across the handbook values alone the ratio is 1.60/0.78 = 2.05; with the "
                      "laboratory 1.90 it is 2.44"))

    centre = "scenario/older-day-centre-group-leaving-by-one-door"
    t750 = 60 / ren_flow(0.75)
    t850 = 60 / ren_flow(0.85)
    t1050 = 60 / ren_flow(1.05)
    rows.append(check(centre, "Ren's line at 0.75 m: about 1.34 a second", 1.34, ren_flow(0.75), "persons/s", 0.01))
    rows.append(check(centre, "60 people pass 750 mm in about 45 s", 45, t750, "s", 0.5))
    rows.append(check(centre, "at 850 mm about 39 s", 39, t850, "s", 0.5))
    rows.append(check(centre, "at 1050 mm about 30 s", 30, t1050, "s", 0.5))
    rows.append(check(centre, "widening from 750 to 1050 mm saves about 15 s", 15, t750 - t1050, "s", 0.5))
    lo, hi = (60 * c for c in REN_AGE_COST_S)
    rows.append(check(centre, "the age cost over 60 people is roughly 8 s at the low end", 8, lo, "s", 0.5))
    rows.append(check(centre, "and roughly 12 s at the high end", 12, hi, "s", 0.6))
    rows.append(check(centre, "a young crowd would clear the same door in about 35 s", 35,
                      t750 - (lo + hi) / 2, "s", 1.0))

    nist = "model/nist-tn-1839-stair-exit-flow-correlation"
    rows.append(check(nist, "with identical floors, T = 2.4 N Pf^(2/3) Df^(1/3)", NIST_T_COEFF_STATED,
                      1 / NIST_COEFF, "coefficient", 0.05,
                      "2.4 is 1/0.42, the whole stair population at the middle-90% mean flow; "
                      "the middle 90% alone at that flow would give 0.9/0.42 = 2.14"))
    return rows


def table():
    rows = []
    for w in WIDTHS_M:
        row = {"width_m": w}
        for name, flow in SPECIFIC_FLOWS.items():
            row[f"{name}_s"] = round(clearance(PLATFORM_LOAD, flow, w))
        rows.append(row)
    return rows


def require_nodes():
    graph = os.environ.get("YIDAM_GRAPH")
    if not graph:
        raise SystemExit("egress-time: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    with open(graph, encoding="utf-8") as fh:
        text = fh.read()
    for node in NODES:
        if node not in text:
            raise SystemExit(f"egress-time: {node} is not in the resolved corpus")


def fmt(value):
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return repr(value)


def emit_rows(lines, key, rows):
    lines.append(f"{key}:")
    for row in rows:
        items = list(row.items())
        lines.append(f"  - {items[0][0]}: {fmt(items[0][1])}")
        lines.extend(f"    {k}: {fmt(v)}" for k, v in items[1:])


def main():
    require_nodes()
    f = SPECIFIC_FLOWS
    times = {k: clearance(PLATFORM_LOAD, v, PLATFORM_WIDTH) for k, v in f.items()}
    # Stair width the code's own yardstick asks for to clear the platform load in 2.5 minutes.
    adb_width = PLATFORM_LOAD / (f["adb_stair"] * 150)

    lines = [
        "format_version: 1",
        "method:",
        "  calculator: .yidam/capabilities/egress-time.py",
        "  rule: |",
        "    T = P / (f·w): load P over specific flow f times effective width w, once a queue",
        "    stands at the bottleneck. Walking to the bottleneck and stragglers are not included.",
        "    Specific flows (persons per metre per second): Seyfried 2009 laboratory 1.90;",
        "    handbook 0.78–1.60 at 1.0 m (Seyfried Table 1); Approved Document B stair 200 per",
        "    metre in 2.5 min (1.33); SFPE stair peak 1.20, read as per metre, which is [open];",
        "    Helbing 2000 calibration 0.73, read as per metre. Older adults through openings",
        "    under 1.2 m use Ren 2019's absolute line J = 2.18b − 0.30. The platform load is the",
        "    illustrative 2,000 persons. A check agrees when the computed figure is within the",
        "    tolerance named on its row, which is set by how the stated figure was rounded.",
        "signals:",
        "  - node: scenario/station-platform-evacuation",
        f"    eg_platform_fastest_s: {round(min(times.values()))}",
        f"    eg_platform_slowest_s: {round(max(times.values()))}",
        f"    eg_platform_adb_stair_s: {round(times['adb_stair'])}",
        f"    eg_platform_adb_width_for_150s_m: {round(adb_width, 1)}",
        "  - node: finding/bottleneck-specific-flow-experiments",
        f"    eg_spread_handbook_ratio: {round(f['handbook_high'] / f['handbook_low'], 2)}",
        f"    eg_spread_with_lab_ratio: {round(f['seyfried_lab'] / f['handbook_low'], 2)}",
        "  - node: model/nist-tn-1839-stair-exit-flow-correlation",
        f"    eg_t_coefficient_whole_population: {round(1 / NIST_COEFF, 2)}",
        f"    eg_t_coefficient_middle_90: {round(0.9 / NIST_COEFF, 2)}",
    ]
    emit_rows(lines, "checks", checks())
    emit_rows(lines, "platform_by_width", table())

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "egress-time.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
