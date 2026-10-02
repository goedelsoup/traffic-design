"""stopping-sight-distance: d = v·t + v²/(2a) under each standard's reaction time and deceleration.

Recomputes the stopping sight distances the corpus states in prose, from the constants each
standard is recorded as assuming, and says where the stated figure and the formula part. Writes
one signal table to $YIDAM_OUT/.yidam/computed/stopping-sight-distance.yml. Standard library only.

The constants are carried here rather than read from the corpus because the nodes hold them as
prose; each one names the node and source that states it. The script still reads those nodes,
so that editing one makes the step stale, and refuses to run if one is missing.
"""

import os

FT = 0.3048      # m per foot, exact
MPH = 0.44704    # m/s per mph, exact
KMH = 1 / 3.6    # m/s per km/h
G = 9.80665      # m/s²

# Reaction time (s) and deceleration (m/s²) per standard.
STANDARDS = {
    # Manual for Streets §7.5.7: 1.5 s and 0.45 g (4.41 m/s²)
    # (design-standard/manual-for-streets-stopping-sight-distance).
    "mfs": (1.5, 4.41),
    # DMRB desirable minimum, as adopted by Design Bulletin 32: 2 s and 2.45 m/s² (0.25 g),
    # MfS §7.5.4 (catalog manual-for-streets-2007).
    "dmrb": (2.0, 2.45),
    # Highway Code stopping distances: 0.67 s and 6.57 m/s², MfS §7.5.5.
    "highway_code": (0.67, 6.57),
    # AASHTO 2018: 2.5 s and 11.2 ft/s², as restated by MDOT 2025
    # (design-standard/aashto-green-book-stopping-sight-distance).
    "aashto": (2.5, 11.2 * FT),
}

# MfS §7.6.4: add 2.4 m for the distance between the driver and the front of the vehicle.
BONNET = 2.4

# MUTCD 2009 Table 2C-4 note 3 (design-parameter/advance-warning-sign-distance): the stop case
# uses a 2.5 s response and 11.2 ft/s², less 180 ft of legibility distance.
WARNING_T, WARNING_A, LEGIBILITY = 2.5, 11.2 * FT, 180 * FT

NODES = (
    "design-parameter/stopping-sight-distance",
    "design-parameter/advance-warning-sign-distance",
    "design-standard/manual-for-streets-stopping-sight-distance",
    "design-standard/aashto-green-book-stopping-sight-distance",
    "human-factor/perception-reaction-time",
)

# Speeds tabulated for every standard, km/h. A choice of this calculator.
SPEEDS_KMH = (20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120)


def ssd(v, t, a):
    return v * t + v * v / (2 * a)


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
    t, a = STANDARDS["mfs"]
    # MfS Table 7.1, "figures rounded" (catalog manual-for-streets-2007, p. 91).
    for kmh, plain, bonnet in ((30, 20, 23), (40, 31, 33), (48, 40, 43), (60, 56, 59)):
        d = ssd(kmh * KMH, t, a)
        rows.append(check("design-standard/manual-for-streets-stopping-sight-distance",
                          f"MfS Table 7.1 at {kmh} km/h: SSD {plain} m", plain, d, "m", 1.0))
        rows.append(check("design-standard/manual-for-streets-stopping-sight-distance",
                          f"MfS Table 7.1 at {kmh} km/h: SSD adjusted for bonnet length {bonnet} m",
                          bonnet, d + BONNET, "m", 1.0))

    t, a = STANDARDS["aashto"]
    d = ssd(30 * MPH, t, a) / FT
    rows.append(check("design-parameter/stopping-sight-distance",
                      "AASHTO via MDOT p. 42: 200 ft of stopping sight distance at 30 mph",
                      200, d, "ft", 5.0,
                      "the design value appears to be rounded up to the next 5 ft; the rounding "
                      "rule is not in the source read"))
    rows.append(check("design-standard/aashto-green-book-stopping-sight-distance",
                      "AASHTO's deceleration is 1 m/s² gentler than MfS's 4.41 m/s²",
                      1.0, STANDARDS["mfs"][1] - STANDARDS["aashto"][1], "m/s²", 0.05))

    # The advance-warning node's own arithmetic at 60 mph, then Table 2C-4's listed values.
    v = 60 * MPH
    full = ssd(v, WARNING_T, WARNING_A) / FT
    rows.append(check("design-parameter/advance-warning-sign-distance",
                      "at 60 mph, 2.5 s and 11.2 ft/s² take about 566 ft", 566, full, "ft", 1.0))
    for mph, listed in ((35, 100), (60, 400), (75, 650)):
        d = (ssd(mph * MPH, WARNING_T, WARNING_A) - LEGIBILITY) / FT
        note = None
        if mph == 35:
            note = "the table lists 100 ft for every speed up to 35 mph, a floor above the formula"
        rows.append(check("design-parameter/advance-warning-sign-distance",
                          f"MUTCD 2009 Table 2C-4, stop case: {listed} ft at {mph} mph",
                          listed, d, "ft", 15.0, note))
    # MUTCD 11th edition with Revision 1, Table 2C-3 note 3 (design-parameter/
    # advance-warning-sign-distance): the stop case is the same 2.5 s and 11.2 ft/s², with no
    # legibility distance named.
    for mph, listed in ((20, 115), (35, 250), (60, 570), (75, 820), (85, 1010)):
        d = ssd(mph * MPH, WARNING_T, WARNING_A) / FT
        rows.append(check("design-parameter/advance-warning-sign-distance",
                          f"MUTCD 11th edition Rev. 1 Table 2C-3, stop case: {listed} ft at {mph} mph",
                          listed, d, "ft", 5.0,
                          "full stopping sight distance with no legibility distance subtracted; the listed values sit 3 to 5 ft above it, which fits AASHTO rounding up to the next 5 ft"))
    return rows


def table():
    rows = []
    for kmh in SPEEDS_KMH:
        row = {"speed_kmh": kmh}
        for name, (t, a) in STANDARDS.items():
            row[f"{name}_m"] = round(ssd(kmh * KMH, t, a), 1)
        rows.append(row)
    return rows


def envelope(rows):
    """The smallest and largest SSD over the standards, each within its stated scope."""
    # MfS applies to streets with 85th-percentile speeds up to 60 km/h (§7.5.1); the Highway
    # Code's figures are not a design standard and are left out of the envelope.
    scoped = []
    for row in rows:
        for name in ("mfs", "dmrb", "aashto"):
            if name == "mfs" and row["speed_kmh"] > 60:
                continue
            scoped.append((row[f"{name}_m"], name, row["speed_kmh"]))
    return min(scoped), max(scoped)


def require_nodes():
    graph = os.environ.get("YIDAM_GRAPH")
    if not graph:
        raise SystemExit("stopping-sight-distance: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    with open(graph, encoding="utf-8") as fh:
        text = fh.read()
    for node in NODES:
        if node not in text:
            raise SystemExit(f"stopping-sight-distance: {node} is not in the resolved corpus")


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
    (lo, lo_std, lo_kmh), (hi, hi_std, hi_kmh) = envelope(rows)
    at50 = next(r for r in rows if r["speed_kmh"] == 50)
    results = checks()

    lines = [
        "format_version: 1",
        "method:",
        "  calculator: .yidam/capabilities/stopping-sight-distance.py",
        "  rule: |",
        "    d = v·t + v²/(2a), with each standard's reaction time t and deceleration a:",
        "    Manual for Streets 1.5 s and 4.41 m/s²; DMRB (Design Bulletin 32) 2 s and 2.45 m/s²;",
        "    Highway Code 0.67 s and 6.57 m/s²; AASHTO 2018 2.5 s and 11.2 ft/s² (3.41 m/s²).",
        f"    The MfS bonnet allowance adds {BONNET} m. The MUTCD 2009 Table 2C-4 stop case uses",
        "    2.5 s and 11.2 ft/s², less 180 ft of legibility; the 11th edition Rev. 1 Table 2C-3",
        "    stop case uses the same inputs with no legibility subtracted. Level road, no grade term.",
        "    The envelope spans MfS up to 60 km/h (its stated scope), DMRB and AASHTO, over",
        "    20–120 km/h; the Highway Code's figures are not a design standard and are left out.",
        "    A check agrees when the computed figure is within the tolerance named on its row,",
        "    which is set by how the stated figure was rounded.",
        "signals:",
        "  - node: design-parameter/stopping-sight-distance",
        f"    ssd_envelope_min_m: {lo}",
        f"    ssd_envelope_max_m: {hi}",
        f"    ssd_envelope_min_case: {fmt(f'{lo_std} at {lo_kmh} km/h')}",
        f"    ssd_envelope_max_case: {fmt(f'{hi_std} at {hi_kmh} km/h')}",
        "  - node: design-standard/manual-for-streets-stopping-sight-distance",
        f"    ssd_at_50kmh_m: {at50['mfs_m']}",
        "  - node: design-standard/aashto-green-book-stopping-sight-distance",
        f"    ssd_at_50kmh_m: {at50['aashto_m']}",
    ]
    emit_rows(lines, "checks", results)
    emit_rows(lines, "by_speed", rows)

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "stopping-sight-distance.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
