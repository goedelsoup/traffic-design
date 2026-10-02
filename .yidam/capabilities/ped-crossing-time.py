"""ped-crossing-time: crossing time = distance / walking speed, under the US and UK timing rules.

Recomputes the pedestrian-timing figures the corpus states in prose: the US change interval
and walk check, the UK clearance period, the shortfall for slow walkers, and the British
crossing-width flow rule. Writes one signal table to
$YIDAM_OUT/.yidam/computed/ped-crossing-time.yml. Standard library only.

The constants are carried here rather than read from the corpus because the nodes hold them as
prose; each one names the node and source that states it. The script still reads those nodes,
so that editing one makes the step stale, and refuses to run if one is missing.
"""

import math
import os

FT = 0.3048      # m per foot, exact

# MUTCD 11th edition §4I.06 ¶07: the change interval is timed at 3.5 ft/s from the kerb; ¶14:
# walk plus change must carry a 3.0 ft/s walker from 6 ft behind the kerb to the far side
# (design-parameter/pedestrian-change-interval, design-parameter/walk-interval-duration).
US_CHANGE_SPEED = 3.5 * FT
US_CHECK_SPEED = 3.0 * FT
US_CHECK_SETBACK = 6 * FT
# MUTCD §4I.06 ¶11: a walk of at least 7 s (design-parameter/walk-interval-duration).
US_WALK_MIN = 7.0
# FHWA Signal Timing Manual Table 5-8: with older pedestrians, the walk carries a 3.0 ft/s
# walker to the centre of the road (design-parameter/walk-interval-duration).
OLDER_WALK_SPEED = 3.0 * FT

# Traffic Signs Manual Chapter 6 §18.6.1–18.6.2: 1.2 m/s conventionally, 1.0 m/s optionally
# (design-standard/tsm-6-pedestrian-clearance-period).
UK_SPEED, UK_SLOW_SPEED = 1.2, 1.0

# NCHRP 562 Table 18–19: 15th-percentile walking speeds, 1.15 m/s at 13–60 and 0.92 m/s over 60
# (human-factor/walking-speed).
P15_YOUNGER, P15_OLDER = 1.15, 0.92

# Asaithambi et al. 2016: the 15 m Mangalore approach, 15th-percentile crossing speed 0.52 m/s
# after the signal and 0.73 m/s before; Indian design guidance 1.2 m/s
# (scenario/fixed-time-signal-added-at-a-mixed-traffic-t-junction).
MANGALORE_WIDTH = 15.0
MANGALORE_P15 = {"before": 0.73, "after": 0.52}
INDIA_DESIGN_SPEED = 1.2

# TSM Chapter 6 §15.7.5: 2.4 m minimum plus 0.5 m for each 125 pedestrians an hour above 600,
# averaged over the four peak hours; §15.6.1 caps it at 10 m (design-parameter/crossing-width).
WIDTH_MIN, WIDTH_STEP, FLOW_STEP, FLOW_BASE, WIDTH_MAX = 2.4, 0.5, 125, 600, 10.0
# Zhang et al. 2012 pp. 8–10: about 1.5 persons per metre per second at peak corridor flow.
PEAK_SPECIFIC_FLOW = 1.5
# The 90 s cycle is the crossing-width node's own assumption.
ASSUMED_CYCLE = 90.0

# Crossing lengths tabulated, m. A choice of this calculator.
LENGTHS = (7.0, 10.0, 15.0, 20.0, 25.0, 30.0)

NODES = (
    "design-parameter/pedestrian-change-interval",
    "design-parameter/walk-interval-duration",
    "design-parameter/crossing-width",
    "design-standard/tsm-6-pedestrian-clearance-period",
    "design-standard/mutcd-pedestrian-walking-speed",
    "human-factor/walking-speed",
    "scenario/fixed-time-signal-added-at-a-mixed-traffic-t-junction",
)


def walk_check(length):
    """Walk the MUTCD ¶14 check needs, given a change interval timed at 3.5 ft/s."""
    return (length + US_CHECK_SETBACK) / US_CHECK_SPEED - length / US_CHANGE_SPEED


def width_for_flow(flow):
    return WIDTH_MIN + WIDTH_STEP * max(0.0, flow - FLOW_BASE) / FLOW_STEP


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
    node = "design-parameter/pedestrian-change-interval"
    # FHWA Signal Timing Manual Table 5-9, at 3.5 ft/s, whole seconds.
    for feet, seconds in ((40, 11), (60, 17), (80, 23), (100, 29)):
        rows.append(check(node, f"Table 5-9: {seconds} s for a {feet} ft crossing at 3.5 ft/s",
                          seconds, feet * FT / US_CHANGE_SPEED, "s", 0.5))
    # FHWA p. 3-2: a 61 ft crossing becomes 76 ft at a 60-degree skew, 18 s becomes 22 s.
    for feet, seconds in ((61, 18), (76, 22)):
        note = None
        if feet == 61:
            note = ("17.4 s; the source appears to round up here, where Table 5-9 rounds "
                    "11.4 s down to 11")
        rows.append(check(node, f"skew example: {seconds} s for {feet} ft at 3.5 ft/s",
                          seconds, feet * FT / US_CHANGE_SPEED, "s", 0.5, note))
    for metres, extra in ((15, 2.2), (25, 3.7)):
        computed = metres / P15_OLDER - metres / US_CHANGE_SPEED
        rows.append(check(node, f"a 0.92 m/s walker needs about {extra} s more than the timing on {metres} m",
                          extra, computed, "s", 0.05))

    node = "design-parameter/walk-interval-duration"
    for metres, walk in ((15, 4.3), (25, 5.9)):
        rows.append(check(node, f"the ¶14 check needs a walk of about {walk} s on {metres} m",
                          walk, walk_check(metres), "s", 0.05))
    # Where the ¶14 walk reaches the 7 s floor: linear in length.
    slope = 1 / US_CHECK_SPEED - 1 / US_CHANGE_SPEED
    crossover = (US_WALK_MIN - US_CHECK_SETBACK / US_CHECK_SPEED) / slope
    rows.append(check(node, "the ¶14 walk exceeds 7 s only beyond about 32 m", 32, crossover, "m", 0.5))
    for metres, walk in ((15, 8.2), (25, 13.7)):
        rows.append(check(node, f"the older-pedestrian rule gives about {walk} s on {metres} m",
                          walk, metres / 2 / OLDER_WALK_SPEED, "s", 0.05))
    rows.append(check(node, "3.0 ft/s is about 0.91 m/s", 0.91, OLDER_WALK_SPEED, "m/s", 0.005))

    node = "design-standard/tsm-6-pedestrian-clearance-period"
    rows.append(check(node, "7 m at 1.0 m/s gives 7 s, rounded up", 7, math.ceil(7 / UK_SLOW_SPEED), "s", 0))
    rows.append(check(node, "7 m at 1.2 m/s gives 6 s, rounded up", 6, math.ceil(7 / UK_SPEED), "s", 0))
    rows.append(check(node, "a 0.92 m/s walker needs about 7.6 s for 7 m", 7.6, 7 / P15_OLDER, "s", 0.05))

    node = "scenario/fixed-time-signal-added-at-a-mixed-traffic-t-junction"
    rows.append(check(node, "a 15th-percentile 0.52 m/s takes about 29 s to cross the 15 m approach",
                      29, MANGALORE_WIDTH / MANGALORE_P15["after"], "s", 0.5))

    node = "design-parameter/crossing-width"
    flow_at_cap = FLOW_BASE + (WIDTH_MAX - WIDTH_MIN) / WIDTH_STEP * FLOW_STEP
    rows.append(check(node, "the flow rule reaches 10 m at about 2,500 pedestrians an hour",
                      2500, flow_at_cap, "ped/h", 25))
    rows.append(check(node, "the rule keeps 250 pedestrians an hour per metre", 250,
                      FLOW_STEP / WIDTH_STEP, "ped/h/m", 0))
    per_cycle = FLOW_STEP / WIDTH_STEP * ASSUMED_CYCLE / 3600
    rows.append(check(node, "on a 90 s cycle, about 6 people per metre waiting each cycle", 6,
                      per_cycle, "ped/m", 0.5))
    rows.append(check(node, "at 1.5 ped/m/s they step off in about 4 s", 4,
                      per_cycle / PEAK_SPECIFIC_FLOW, "s", 0.5))
    return rows


def table():
    rows = []
    for length in LENGTHS:
        us = length / US_CHANGE_SPEED
        rows.append({
            "length_m": length,
            "us_change_s": round(us, 1),
            "us_walk_check_s": round(walk_check(length), 1),
            "us_walk_s": round(max(US_WALK_MIN, walk_check(length)), 1),
            "us_older_walk_s": round(length / 2 / OLDER_WALK_SPEED, 1),
            "uk_clearance_s": math.ceil(length / UK_SPEED),
            "uk_clearance_slow_s": math.ceil(length / UK_SLOW_SPEED),
            "p15_younger_s": round(length / P15_YOUNGER, 1),
            "p15_older_s": round(length / P15_OLDER, 1),
            "p15_older_shortfall_us_s": round(length / P15_OLDER - us, 1),
            "p15_older_shortfall_uk_s": round(length / P15_OLDER - length / UK_SPEED, 1),
        })
    return rows


def require_nodes():
    graph = os.environ.get("YIDAM_GRAPH")
    if not graph:
        raise SystemExit("ped-crossing-time: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    with open(graph, encoding="utf-8") as fh:
        text = fh.read()
    for node in NODES:
        if node not in text:
            raise SystemExit(f"ped-crossing-time: {node} is not in the resolved corpus")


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
    at15 = next(r for r in rows if r["length_m"] == 15.0)
    m = {k: round(MANGALORE_WIDTH / v, 1) for k, v in MANGALORE_P15.items()}

    lines = [
        "format_version: 1",
        "method:",
        "  calculator: .yidam/capabilities/ped-crossing-time.py",
        "  rule: |",
        "    Crossing time = length / walking speed. US: change interval at 3.5 ft/s from the",
        "    kerb; walk the larger of 7 s and the ¶14 check, which carries a 3.0 ft/s walker from",
        "    6 ft behind the kerb, net of the change interval; the older-pedestrian walk carries",
        "    3.0 ft/s to the centre. UK: clearance at 1.2 m/s, or 1.0 m/s, rounded up to whole",
        "    seconds. Shortfall is the extra time a 15th-percentile walker over 60 (0.92 m/s,",
        "    NCHRP 562) needs beyond the timing. Lengths are illustrative. The flow-rule checks",
        "    use the crossing-width node's own 90 s cycle and the 1.5 ped/m/s corridor peak.",
        "    A check agrees when the computed figure is within the tolerance named on its row.",
        "signals:",
        "  - node: design-parameter/pedestrian-change-interval",
        f"    pct_change_15m_s: {at15['us_change_s']}",
        f"    pct_shortfall_older_p15_15m_s: {at15['p15_older_shortfall_us_s']}",
        "  - node: design-standard/tsm-6-pedestrian-clearance-period",
        f"    pct_shortfall_older_p15_15m_s: {at15['p15_older_shortfall_uk_s']}",
        "  - node: scenario/fixed-time-signal-added-at-a-mixed-traffic-t-junction",
        f"    pct_p15_crossing_before_s: {m['before']}",
        f"    pct_p15_crossing_after_s: {m['after']}",
        f"    pct_design_crossing_s: {round(MANGALORE_WIDTH / INDIA_DESIGN_SPEED, 1)}",
    ]
    emit_rows(lines, "checks", checks())
    emit_rows(lines, "by_length", rows)

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "ped-crossing-time.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
