"""clearance-interval: the kinematic yellow y = t + v/(2a + 2Gg) and all-red r = (W + L)/v.

Recomputes the change-interval figures the corpus states in prose, from the ITE inputs and the
NCHRP 731 field values, and tabulates the Type I dilemma zone that a yellow held at the US
3 s floor leaves. Writes one signal table to $YIDAM_OUT/.yidam/computed/clearance-interval.yml.
Standard library only.

The constants are carried here rather than read from the corpus because the nodes hold them as
prose; each one names the node and source that states it. The script still reads those nodes,
so that editing one makes the step stale, and refuses to run if one is missing.
"""

import os

FT = 0.3048      # m per foot, exact
MPH = 0.44704    # m/s per mph, exact
KMH = 1 / 3.6    # m/s per km/h
G = 9.80665      # m/s²

# ITE kinematic inputs: 1.0 s and 10 ft/s², as NCHRP 731 p. 31 quotes them
# (finding/nchrp-731-brake-response-deceleration) and as Retting et al. 2002 applied them
# (finding/retting-2002-change-interval-retiming).
ITE_T, ITE_A = 1.0, 10 * FT

# NCHRP 731 Table 12, first-to-stop drivers at yellow onset: brake-response time (s) and
# deceleration (ft/s²) at the mean, 15th and 85th percentiles.
N731_T = {"mean": 1.00, "p15": 0.68, "p85": 1.33}
N731_A = {"mean": 10.08 * FT, "p15": 7.32 * FT, "p85": 12.89 * FT}

# MUTCD 2009 §4D.26 ¶14: yellow "should have a minimum duration of 3 seconds and a maximum
# duration of 6 seconds" (design-standard/mutcd-2009-yellow-change-interval).
YELLOW_MIN, YELLOW_MAX = 3.0, 6.0

# Retting, Chapline and Williams 2002: re-timed yellows "ranged from 2.6 to 5.4 s"
# (finding/retting-2002-change-interval-retiming).
RETTING_RANGE = (2.6, 5.4)

# Passenger car length, "about 4.5 m" (vehicle-type/passenger-car).
CAR_LENGTH = 4.5

# Crossing distances for the all-red and dilemma-zone tables, stop line to the far side of the
# conflicting path, m. A choice of this calculator, not a source's.
WIDTHS = (15.0, 25.0)

# Approach speeds tabulated, mph. A choice of this calculator.
SPEEDS_MPH = (25, 30, 35, 40, 45, 50, 55, 60, 65)

NODES = (
    "design-parameter/yellow-change-interval",
    "design-standard/mutcd-2009-yellow-change-interval",
    "finding/nchrp-731-brake-response-deceleration",
    "finding/retting-2002-change-interval-retiming",
    "mechanism/yellow-interval-dilemma-zone",
    "vehicle-type/passenger-car",
)


def yellow(v, t, a, grade=0.0):
    return t + v / (2 * a + 2 * grade * G)


def speed_for_yellow(y, t, a):
    """The level-road approach speed at which the kinematic yellow equals y."""
    return (y - t) * 2 * a


def all_red(v, width, length=CAR_LENGTH):
    return (width + length) / v


def zone_at_fixed_yellow(v, y, t, a):
    """Type I zone length (m) when the yellow is held at y and the all-red is the ITE one.

    A driver can stop from x ≥ v·t + v²/(2a). With the all-red set to (W + L)/v, a driver can
    clear before conflicting traffic is released from x ≤ v·y. The zone is the gap between the
    two, and is zero when y is at least the kinematic yellow.
    """
    return max(0.0, v * t + v * v / (2 * a) - v * y)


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
    rows = []
    # The yellow node uses t = 1 s and a = 3.05 m/s² on the level.
    node = "design-parameter/yellow-change-interval"
    for y, ms, kmh in ((3.0, 12, 44), (6.0, 30, 110)):
        v = speed_for_yellow(y, ITE_T, ITE_A)
        rows.append(check(node, f"the formula gives {y:g} s at about {ms} m/s", ms, v, "m/s", 0.5))
        rows.append(check(node, f"the formula gives {y:g} s at about {kmh} km/h", kmh, v / KMH, "km/h", 1.0))

    node = "finding/nchrp-731-brake-response-deceleration"
    for mph in (30, 45, 60):
        v = mph * MPH
        diff = yellow(v, N731_T["mean"], N731_A["mean"]) - yellow(v, ITE_T, ITE_A)
        rows.append(check(node, f"the field means match ITE's inputs: same yellow at {mph} mph",
                          0.0, diff, "s", 0.05))
    return rows


def retting():
    """The level-road approach speeds that the re-timed yellows imply under ITE's inputs."""
    rows = []
    for y in RETTING_RANGE:
        v = speed_for_yellow(y, ITE_T, ITE_A)
        rows.append({
            "yellow_s": y,
            "implied_speed_mph": round(v / MPH, 1),
            "implied_speed_kmh": round(v / KMH, 1),
            "below_mutcd_2009_floor": y < YELLOW_MIN,
        })
    return rows


def table():
    rows = []
    for mph in SPEEDS_MPH:
        v = mph * MPH
        y_ite = yellow(v, ITE_T, ITE_A)
        row = {
            "speed_mph": mph,
            "speed_kmh": round(v / KMH, 1),
            "yellow_ite_s": round(y_ite, 2),
            "yellow_ite_up_3pct_s": round(yellow(v, ITE_T, ITE_A, 0.03), 2),
            "yellow_ite_down_3pct_s": round(yellow(v, ITE_T, ITE_A, -0.03), 2),
            "yellow_n731_mean_s": round(yellow(v, N731_T["mean"], N731_A["mean"]), 2),
            # The slow-reaction, gentle-braking corner. NCHRP 731 found the two seldom fall on
            # the same driver, so this is an outer bound, not a design case.
            "yellow_n731_p85t_p15a_s": round(yellow(v, N731_T["p85"], N731_A["p15"]), 2),
            "yellow_ite_within_mutcd_range": YELLOW_MIN <= y_ite <= YELLOW_MAX,
            "zone_at_3s_yellow_m": round(zone_at_fixed_yellow(v, YELLOW_MIN, ITE_T, ITE_A), 1),
        }
        for w in WIDTHS:
            row[f"all_red_{w:g}m_s"] = round(all_red(v, w), 2)
        rows.append(row)
    return rows


def require_nodes():
    graph = os.environ.get("YIDAM_GRAPH")
    if not graph:
        raise SystemExit("clearance-interval: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    with open(graph, encoding="utf-8") as fh:
        text = fh.read()
    for node in NODES:
        if node not in text:
            raise SystemExit(f"clearance-interval: {node} is not in the resolved corpus")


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
    rows = table()
    implied = retting()
    at45 = next(r for r in rows if r["speed_mph"] == 45)
    at50 = next(r for r in rows if r["speed_mph"] == 50)
    floor = speed_for_yellow(YELLOW_MIN, ITE_T, ITE_A)
    ceiling = speed_for_yellow(YELLOW_MAX, ITE_T, ITE_A)

    lines = [
        "format_version: 1",
        "method:",
        "  calculator: .yidam/capabilities/clearance-interval.py",
        "  rule: |",
        "    Yellow y = t + v/(2a + 2Gg); all-red r = (W + L)/v. ITE inputs t = 1.0 s and",
        "    a = 10 ft/s² (3.05 m/s²); NCHRP 731 Table 12 means 1.00 s and 10.08 ft/s², and its",
        "    85th-percentile brake response (1.33 s) with 15th-percentile deceleration",
        "    (7.32 ft/s²) as an outer bound. Grades of ±3% where named; level otherwise.",
        f"    L = {CAR_LENGTH} m (passenger car). Crossing distances W of {WIDTHS[0]:g} and {WIDTHS[1]:g} m are",
        "    illustrative, not from a source.",
        "    The Type I zone at a fixed yellow is v·t + v²/(2a) − v·y with the ITE all-red: the",
        "    stretch from which a driver can neither stop comfortably nor clear before conflicting",
        "    release (Gazis, Herman and Maradudin's construction).",
        "    A check agrees when the computed figure is within the tolerance named on its row.",
        "signals:",
        "  - node: design-parameter/yellow-change-interval",
        f"    ci_yellow_3s_speed_kmh: {round(floor / KMH, 1)}",
        f"    ci_yellow_6s_speed_kmh: {round(ceiling / KMH, 1)}",
        "  - node: finding/nchrp-731-brake-response-deceleration",
        f"    ci_yellow_45mph_ite_s: {at45['yellow_ite_s']}",
        f"    ci_yellow_45mph_field_mean_s: {at45['yellow_n731_mean_s']}",
        f"    ci_yellow_45mph_slow_gentle_s: {at45['yellow_n731_p85t_p15a_s']}",
        "  - node: finding/retting-2002-change-interval-retiming",
        f"    ci_implied_speed_min_mph: {implied[0]['implied_speed_mph']}",
        f"    ci_implied_speed_max_mph: {implied[1]['implied_speed_mph']}",
        "  - node: mechanism/yellow-interval-dilemma-zone",
        f"    ci_zone_50mph_3s_yellow_m: {at50['zone_at_3s_yellow_m']}",
    ]
    emit_rows(lines, "checks", checks())
    emit_rows(lines, "retting_implied_speeds", implied)
    emit_rows(lines, "by_speed", rows)

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "clearance-interval.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
