"""ped-dynamics-archive: specific flow through a bottleneck, recomputed from Jülich trajectories.

Connector for the Jülich Pedestrian Dynamics Data Archive (ped.fz-juelich.de/da). It reads the
2005 Rotunde bottleneck experiment (DOI 10.34735/ped.2005.2), the one behind Seyfried et al.
2009, from the archive's own trajectory zip and run metadata, and recomputes each run's flow
from the times pedestrians cross a line across the bottleneck. It then checks the specific
flows finding/bottleneck-specific-flow-experiments states against the recomputed ones. Writes
$YIDAM_OUT/.yidam/computed/ped-dynamics-archive.yml. Standard library only.

Offline by default. `yidam run` invokes it against the committed fixture, which is the archive's
files byte for byte, so a run is hermetic and repeatable. `--fetch` downloads the same files
again into the fixture directory, for a person to commit as a `refresh:` when the archive
changes; it is never run by `yidam run`.
"""

import hashlib
import io
import json
import os
import sys
import urllib.request
import zipfile

FIXTURE = ".yidam/capabilities/fixtures/ped-dynamics-archive/2005bottleneck1"
SOURCE = "http://ped.fz-juelich.de/experiments/2005.12.07_Juelich_Rotunde_Bottleneck/data"
FILES = ("trajectories_txt.zip", "2005bottleneck1_metadata.json")
DOI = "10.34735/ped.2005.2"

# Frames per second of the time column, "s:frame" (archive readme).
FPS = 25
# The bottleneck runs from y = 1.7 m (entrance) to y = −1.1 m (exit) in the run geometry, and
# walkers move toward −y. Flow is counted at its middle; MEASURE_LINES are the sensitivity check.
MEASURE_LINE = 0.3
MEASURE_LINES = (0.0, 0.3, 0.6)

# Specific flows the finding states for N = 60 at 0.8–1.2 m, persons per metre per second
# (Seyfried et al. 2009, as finding/bottleneck-specific-flow-experiments quotes them), and the
# slope of the "1.9 b" line in its Figure 9.
STATED_N60 = {0.8: 1.61, 0.9: 1.86, 1.0: 1.90, 1.1: 1.93, 1.2: 1.97}
STATED_SLOPE = 1.9

NODES = ("finding/bottleneck-specific-flow-experiments",)


def fetch():
    os.makedirs(FIXTURE, exist_ok=True)
    for name in FILES:
        with urllib.request.urlopen(f"{SOURCE}/{name}", timeout=60) as resp:
            body = resp.read()
        with open(os.path.join(FIXTURE, name), "wb") as fh:
            fh.write(body)
        print(f"{name}: {len(body)} bytes, sha256 {hashlib.sha256(body).hexdigest()}")


def sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def load_runs():
    """Trajectories per published run, keyed by file stem: {id: [(t, x, y), ...]}."""
    runs = {}
    with zipfile.ZipFile(os.path.join(FIXTURE, "trajectories_txt.zip")) as zf:
        for name in sorted(zf.namelist()):
            base = os.path.basename(name)
            if name.startswith("__MACOSX") or not base.endswith(".txt") or "_" not in base:
                continue
            tracks = {}
            for line in io.TextIOWrapper(zf.open(name), encoding="ascii"):
                parts = line.split()
                if len(parts) < 4:
                    continue
                sec, frame = parts[1].split(":")
                t = int(sec) + int(frame) / FPS
                tracks.setdefault(int(parts[0]), []).append((t, float(parts[2]), float(parts[3])))
            runs[base[:-4]] = tracks
    return runs


def load_metadata():
    with open(os.path.join(FIXTURE, "2005bottleneck1_metadata.json"), encoding="utf-8") as fh:
        params = json.load(fh)["experiment"]["parameters"]
    return params


def crossings(tracks, y0):
    """Time each walker first crosses y = y0 moving toward −y, linearly interpolated."""
    times = []
    for pts in tracks.values():
        pts = sorted(pts)
        for (t1, _, y1), (t2, _, y2) in zip(pts, pts[1:]):
            if y1 >= y0 > y2:
                times.append(t1 + (t2 - t1) * (y1 - y0) / (y1 - y2))
                break
    return sorted(times)


def run_rows(runs):
    rows = []
    for stem, tracks in sorted(runs.items()):
        width = int(stem[:3]) / 100
        n = int(stem[4:])
        flows = {}
        for y0 in MEASURE_LINES:
            c = crossings(tracks, y0)
            span = c[-1] - c[0]
            flows[y0] = (len(c), span)
        crossed, span = flows[MEASURE_LINE]
        spread = [n / s / width for _, s in flows.values()]
        rows.append({
            "run": stem,
            "width_m": width,
            "participants": n,
            "tracks": len(tracks),
            "crossed": crossed,
            "span_s": round(span, 2),
            "flow_n_over_dt": round(n / span, 3),
            "specific_flow_n_over_dt": round(n / span / width, 3),
            "specific_flow_n_minus_1_over_dt": round((crossed - 1) / span / width, 3),
            "specific_flow_line_min": round(min(spread), 3),
            "specific_flow_line_max": round(max(spread), 3),
        })
    return rows


def check(node, claim, stated, computed, unit, tolerance, note=None, extra=None):
    row = {
        "node": node,
        "claim": claim,
        "stated": stated,
        "computed": round(computed, 3),
        "unit": unit,
        "difference": round(computed - stated, 3) + 0.0,
        "tolerance": tolerance,
        "agrees": abs(computed - stated) <= tolerance,
    }
    if extra:
        row.update(extra)
    if note:
        row["note"] = note
    return row


def checks(rows):
    node = NODES[0]
    out = []
    n60 = {r["width_m"]: r for r in rows if r["participants"] == 60}
    for width, stated in STATED_N60.items():
        out.append(check(node, f"N = 60 at {width} m: specific flow {stated}", stated,
                         n60[width]["specific_flow_n_over_dt"], "persons/m/s", 0.005,
                         "J = N / Δt between the first and last crossing of the mid-line; the "
                         "line range is the same with the line at y = 0.0 to 0.6 m",
                         {"line_min": n60[width]["specific_flow_line_min"],
                          "line_max": n60[width]["specific_flow_line_max"]}))
    pts = [(r["width_m"], r["flow_n_over_dt"]) for r in n60.values()]
    slope = sum(b * j for b, j in pts) / sum(b * b for b, _ in pts)
    out.append(check(node, "flow consistent with the line J = 1.9 b", STATED_SLOPE, slope,
                     "persons/m/s", 0.05,
                     "least squares through the origin on the five N = 60 runs only; the paper's "
                     "line also spans four other laboratory data sets"))
    return out, slope


def require_nodes():
    graph = os.environ.get("YIDAM_GRAPH")
    if not graph:
        raise SystemExit("ped-dynamics-archive: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    with open(graph, encoding="utf-8") as fh:
        text = fh.read()
    for node in NODES:
        if node not in text:
            raise SystemExit(f"ped-dynamics-archive: {node} is not in the resolved corpus")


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
    if sys.argv[1:] == ["--fetch"]:
        fetch()
        return
    require_nodes()
    runs = load_runs()
    meta = load_metadata()
    listed = len(meta)
    published = sum(1 for p in meta if p.get("status") == "published")
    single = sum(1 for p in meta if p.get("number_participants") == 1)
    rows = run_rows(runs)
    rows_checks, slope = checks(rows)
    n60 = [r for r in rows if r["participants"] == 60]

    lines = [
        "format_version: 1",
        "method:",
        "  connector: .yidam/capabilities/ped-dynamics-archive.py",
        "  source:",
        f"    doi: \"{DOI}\"",
        f"    url: \"{SOURCE}\"",
        "    files:",
    ]
    for name in FILES:
        lines.append(f"      - name: \"{name}\"")
        lines.append(f"        sha256: \"{sha256(os.path.join(FIXTURE, name))}\"")
    lines += [
        "  rule: |",
        "    Each run's trajectories are read from the archive's zip, offline, from the committed",
        "    fixture. A walker's crossing time is when their track first passes y = 0.3 m, the",
        "    middle of the 2.8 m bottleneck, moving toward its exit, interpolated between frames.",
        "    Flow is N / Δt, the participants over the time from the first crossing to the last,",
        "    and specific flow divides it by the bottleneck width. (N − 1) / Δt, the gap-based",
        "    reading, is given beside it. line_min and line_max are the specific flow with the",
        "    line at y = 0.0, 0.3 and 0.6 m. A check agrees when the computed figure is within",
        "    the tolerance on its row, set by the rounding of the stated figure.",
        "signals:",
        f"  - node: {NODES[0]}",
        f"    pda_runs_listed: {listed}",
        f"    pda_runs_published: {published}",
        f"    pda_runs_single_walker: {single}",
        f"    pda_n60_specific_flow_min: {min(r['specific_flow_n_over_dt'] for r in n60)}",
        f"    pda_n60_specific_flow_max: {max(r['specific_flow_n_over_dt'] for r in n60)}",
        f"    pda_n60_slope_through_origin: {round(slope, 3)}",
        f"    pda_max_line_spread: {max(round(r['specific_flow_line_max'] - r['specific_flow_line_min'], 3) for r in rows)}",
    ]
    emit_rows(lines, "checks", rows_checks)
    emit_rows(lines, "runs", rows)

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "ped-dynamics-archive.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
