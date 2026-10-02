"""impact-speed: the speed at which a braking vehicle reaches a pedestrian a given distance ahead.

A driver at speed v sees a pedestrian x metres ahead, reacts for t seconds, then brakes at a
constant deceleration a. The vehicle reaches the pedestrian at v if x ≤ v·t, at
√(v² − 2a(x − v·t)) if that is positive, and not at all otherwise. Each impact speed is set
against the 30 km/h tolerance and Tefft's 2013 fatality-risk points, and the Tefft figures the
corpus states in prose are recomputed. Writes one signal table to
$YIDAM_OUT/.yidam/computed/impact-speed.yml. Standard library only.

The constants are carried here rather than read from the corpus because the nodes hold them as
prose; each one names the node and source that states it. The script still reads those nodes,
so that editing one makes the step stale, and refuses to run if one is missing.
"""

import math
import os

FT = 0.3048      # m per foot, exact
MPH = 0.44704    # m/s per mph, exact
KMH = 1 / 3.6    # m/s per km/h

# Reaction time (s) and deceleration (m/s²).
DRIVERS = {
    # Manual for Streets §7.5.7: 1.5 s and 0.45 g, for an unexpected hazard on a street
    # (human-factor/perception-reaction-time; design-standard/manual-for-streets-stopping-sight-distance).
    "mfs": (1.5, 4.41),
    # AASHTO 2018: 2.5 s and 11.2 ft/s² (design-standard/aashto-green-book-stopping-sight-distance).
    "aashto": (2.5, 11.2 * FT),
}

# Safe System impact speed a pedestrian can be expected to survive
# (human-factor/pedestrian-impact-tolerance, design_value).
TOLERANCE_KMH = 30

# Tefft risk of death (%) by impact speed (mph), pedestrians aged 15+
# (finding/tefft-impact-speed-fatality-risk): 2013 peer-reviewed points, then the 2011 report's.
TEFFT_2013 = ((24.1, 10), (32.5, 25), (40.6, 50), (48.0, 75), (54.6, 90))
TEFFT_2011 = ((23, 10), (32, 25), (42, 50), (50, 75), (58, 90))
# Tefft 2011: a 70-year-old's risk matched a 30-year-old's at an impact 10.4 mph faster
# (scenario/school-zone-camera-crossing).
AGE_SHIFT_2011_MPH = 10.4

NODES = (
    "human-factor/pedestrian-impact-tolerance",
    "human-factor/perception-reaction-time",
    "finding/tefft-impact-speed-fatality-risk",
    "performance-measure/impact-speed",
    "scenario/school-zone-camera-crossing",
    "scenario/greenway-trail-crossing-of-a-35-mph-street",
    "design-standard/manual-for-streets-stopping-sight-distance",
    "design-standard/aashto-green-book-stopping-sight-distance",
)

# Initial speeds (km/h) and pedestrian distances (m) tabulated. A choice of this calculator.
SPEEDS_KMH = (30, 40, 50, 60, 70)
DISTANCES_M = (5, 10, 15, 20, 25, 30, 35, 40, 50, 60)


def impact(v, x, t, a):
    """Impact speed (m/s) for initial speed v (m/s) and pedestrian distance x (m); 0 if it stops."""
    braking = x - v * t
    if braking <= 0:
        return v
    sq = v * v - 2 * a * braking
    return math.sqrt(sq) if sq > 0 else 0.0


def distance_for(v, u, t, a):
    """The distance beyond which the impact speed is at most u (m/s)."""
    return v * t + (v * v - u * u) / (2 * a)


def interp(points, x):
    """Linear interpolation over (x, y) points; None outside their range."""
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return None


def inverse(points, y):
    return interp([(b, a) for a, b in points], y)


def check(node, claim, stated, computed, unit, tolerance, note=None):
    row = {
        "node": node,
        "claim": claim,
        "stated": stated,
        "computed": round(computed, 1),
        "unit": unit,
        "difference": round(computed - stated, 1) + 0.0,
        "tolerance": tolerance,
        "agrees": abs(computed - stated) <= tolerance,
    }
    if note:
        row["note"] = note
    return row


def checks():
    rows = []
    tefft = "finding/tefft-impact-speed-fatality-risk"
    rows.append(check(tefft, "the 2013 50% death-risk speed, 40.6 mph, is about 65 km/h",
                      65, 40.6 * MPH / KMH, "km/h", 0.5))
    rows.append(check(tefft, "the 2011 and 2013 versions diverge by 3.4 mph at 90%",
                      3.4, TEFFT_2011[-1][0] - TEFFT_2013[-1][0], "mph", 0.05))
    rows.append(check(tefft, "Tefft 2011: death risk rose about 2.8 points per mph between 32 and 50 mph",
                      2.8, (75 - 25) / (50 - 32), "points/mph", 0.05,
                      "the stated slope is the report's regression estimate; the chord through "
                      "its tabulated points gives the same figure"))
    for node in ("scenario/greenway-trail-crossing-of-a-35-mph-street",
                 "scenario/school-zone-camera-crossing"):
        rows.append(check(node, "Tefft 2011 at 35 mph, interpolating linearly: about 33%",
                          33, interp(TEFFT_2011, 35), "%", 1.0))
    school = "scenario/school-zone-camera-crossing"
    rows.append(check(school, "Tefft 2011 at the 25 mph limit, interpolating linearly: about 13%",
                      13, interp(TEFFT_2011, 25), "%", 1.0))
    rows.append(check(school, "for a 70-year-old the 25% risk falls at about 22 mph",
                      22, inverse(TEFFT_2011, 25) - AGE_SHIFT_2011_MPH, "mph", 0.5))
    return rows


def table():
    rows = []
    for name, (t, a) in DRIVERS.items():
        for kmh in SPEEDS_KMH:
            v = kmh * KMH
            row = {"driver": name, "speed_kmh": kmh,
                   "stops_within_m": round(distance_for(v, 0, t, a), 1),
                   "below_tolerance_beyond_m": round(distance_for(v, TOLERANCE_KMH * KMH, t, a), 1)}
            for x in DISTANCES_M:
                row[f"at_{x}m_kmh"] = round(impact(v, x, t, a) / KMH, 1)
            rows.append(row)
    return rows


def risk_2013(kmh):
    """Tefft 2013 death risk (%) at an impact speed, or None outside 24.1–54.6 mph."""
    r = interp(TEFFT_2013, kmh * KMH / MPH)
    return None if r is None else round(r, 1)


def require_nodes():
    graph = os.environ.get("YIDAM_GRAPH")
    if not graph:
        raise SystemExit("impact-speed: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    with open(graph, encoding="utf-8") as fh:
        text = fh.read()
    for node in NODES:
        if node not in text:
            raise SystemExit(f"impact-speed: {node} is not in the resolved corpus")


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
    t, a = DRIVERS["mfs"]
    v30, v50 = 30 * KMH, 50 * KMH
    stop30 = distance_for(v30, 0, t, a)
    hit50 = impact(v50, stop30, t, a) / KMH
    beyond50 = distance_for(v50, TOLERANCE_KMH * KMH, t, a)
    ta, aa = DRIVERS["aashto"]
    beyond50_aashto = distance_for(v50, TOLERANCE_KMH * KMH, ta, aa)
    # At 35 mph, how far ahead a pedestrian must be for the impact to fall below the 25 mph limit.
    v35 = 35 * MPH
    below_limit_35 = distance_for(v35, 25 * MPH, t, a)

    lines = [
        "format_version: 1",
        "method:",
        "  calculator: .yidam/capabilities/impact-speed.py",
        "  rule: |",
        "    A driver at speed v sees a pedestrian x metres ahead, reacts for t, then brakes at a",
        "    constant a. Impact speed is v if x ≤ v·t, √(v² − 2a(x − v·t)) if positive, else 0.",
        "    Drivers: Manual for Streets 1.5 s and 4.41 m/s²; AASHTO 2018 2.5 s and 11.2 ft/s².",
        "    Level road, no grade term, no steering; the pedestrian is treated as standing still.",
        f"    The tolerance is {TOLERANCE_KMH} km/h. Risk is Tefft 2013 interpolated linearly in mph",
        "    between its points; it is null below 24.1 mph (10%) and above 54.6 mph (90%), where",
        "    the source gives no point. A check agrees when the computed figure is within the",
        "    tolerance named on its row, which is set by how the stated figure was rounded.",
        "signals:",
        "  - node: human-factor/pedestrian-impact-tolerance",
        f"    is_tolerance_mph: {round(TOLERANCE_KMH * KMH / MPH, 1)}",
        f"    is_50kmh_below_tolerance_beyond_m: {round(beyond50, 1)}",
        f"    is_50kmh_below_tolerance_beyond_m_aashto: {round(beyond50_aashto, 1)}",
        "  - node: performance-measure/impact-speed",
        f"    is_30kmh_stops_within_m: {round(stop30, 1)}",
        f"    is_50kmh_impact_there_kmh: {round(hit50, 1)}",
        f"    is_50kmh_risk_there_pct: {fmt(risk_2013(hit50))}",
        "  - node: scenario/school-zone-camera-crossing",
        f"    is_35mph_below_25mph_beyond_m: {round(below_limit_35, 1)}",
    ]
    emit_rows(lines, "checks", checks())
    emit_rows(lines, "by_speed", table())
    risk = [{"impact_kmh": k, "impact_mph": round(k * KMH / MPH, 1), "risk_2013_pct": risk_2013(k)}
            for k in (30, 40, 50, 60, 70, 80)]
    emit_rows(lines, "tefft_2013_risk", risk)

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "impact-speed.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
