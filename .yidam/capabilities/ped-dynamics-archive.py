"""ped-dynamics-archive: specific flow through a bottleneck, recomputed from Jülich trajectories.

Connector for the Jülich Pedestrian Dynamics Data Archive (ped.fz-juelich.de/da). It reads the
2005 Rotunde bottleneck experiment (DOI 10.34735/ped.2005.2), the one behind Seyfried et al.
2009, from the archive's own trajectory zip and run metadata, and recomputes each run's flow
from the times pedestrians cross a line across the bottleneck. It then checks the specific
flows finding/bottleneck-specific-flow-experiments states against the recomputed ones. It also
reads three later experiments, as crossing times kept from the archive's files: the Düsseldorf
Caserne width series (10.34735/ped.2006.2), the HERMES wide exits (10.34735/ped.2009.6) and the
2018 Rotunde runs that varied motivation (10.34735/ped.2018.4). Writes
$YIDAM_OUT/.yidam/computed/ped-dynamics-archive.yml. Standard library only.

Offline by default. `yidam run` invokes it against the committed fixture: the 2005 archive files
byte for byte, and the later experiments' crossing times with each source file's sha256. So a
run is hermetic and repeatable. `--fetch` downloads the files again and rebuilds the fixture, for a person to commit as a `refresh:` when the archive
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

NODES = ("finding/bottleneck-specific-flow-experiments",
         "finding/bottleneck-flow-wide-exits",
         "finding/bottleneck-flow-motivation")

# Three later experiments, held as crossing times rather than byte for byte: their trajectory
# zips are 3.8–11.5 MB each. `--fetch` downloads the archive's files, records each one's size
# and sha256, and keeps only the time each walker first crosses each line in `lines`, moving in
# `sign` along `axis`, inside the opening's lateral bounds plus a 0.2 m margin. `line` is the
# opening's middle, where flow is counted; the others are the sensitivity check.
#   eg2006: Düsseldorf Caserne, a corridor 4 m long from y = 0 to 4, walkers move toward +y.
#   ao2009: HERMES "AO", an opening 1 m long from y = 0.5 to −0.5, walkers move toward −y.
#   rotation2018: Jülich Rotunde, a door 0.13 m deep from x = 0 to −0.13, walkers move toward −x.
DATASETS = {
    "eg2006": {
        "doi": "10.34735/ped.2006.2",
        "base": "http://ped.fz-juelich.de/experiments/2006.11.27_Duesseldorf_Casern/data/eg",
        "zip": "2006bottleneck2_trajectories_txt.zip",
        "metadata": "2006bottleneck2_metadata.json",
        "fps": 25, "scale": 0.01, "axis": "y", "sign": 1,
        "lines": (0.5, 2.0, 3.5), "line": 2.0,
    },
    "ao2009": {
        "doi": "10.34735/ped.2009.6",
        "base": "http://ped.fz-juelich.de/experiments/2009.05.12_Duesseldorf_Messe_Hermes/data/zip",
        "zip": "2009bottleneck_trajectories_txt.zip",
        "metadata": "2009bottleneck_metadata.json",
        "fps": 16, "scale": 0.01, "axis": "y", "sign": -1,
        "lines": (0.4, 0.0, -0.4), "line": 0.0,
    },
    "rotation2018": {
        "doi": "10.34735/ped.2018.4",
        "base": "http://ped.fz-juelich.de/data/experiments/2018.12.17_Juelich_Rotunde_Rotation/data",
        "zip": "trajectories_txt.zip",
        "metadata": "2018rotation_metadata.json",
        "fps": 25, "scale": 1.0, "axis": "x", "sign": -1,
        "lines": (0.0, -0.065, -0.13), "line": -0.065,
    },
}
COMPACT = ".yidam/capabilities/fixtures/ped-dynamics-archive/{}/crossings.json"
LATERAL_MARGIN = 0.2

# Liao et al. 2016: "The slope of the linear function is approximately 1.9 (m·s)−1 with
# bottleneck width ranging from 0.7 m to 5.0 m". Their flows are Voronoi flows in the steady
# state, measured at the bottleneck's entrance, and include a series the archive does not hold.
STATED_WIDE_SLOPE = 1.9


def fetch():
    os.makedirs(FIXTURE, exist_ok=True)
    for name in FILES:
        with urllib.request.urlopen(f"{SOURCE}/{name}", timeout=60) as resp:
            body = resp.read()
        with open(os.path.join(FIXTURE, name), "wb") as fh:
            fh.write(body)
        print(f"{name}: {len(body)} bytes, sha256 {hashlib.sha256(body).hexdigest()}")


def download(url):
    with urllib.request.urlopen(url, timeout=300) as resp:
        return resp.read()


def run_specs(key, meta):
    """(run name, width, motivation or None, lateral bounds) per published run."""
    exp = meta["experiment"]
    specs = []
    if key == "eg2006":
        # The width series only. The l runs vary the corridor's length at 1.2 m, and their
        # mid-line is not the opening's middle.
        for r in exp["parameters"]:
            if not (r["run_name"][0] == "b" and r["run_name"][1:].isdigit()):
                continue
            b = float(r["parameters"]["bottleneck_width"])
            specs.append((r["run_name"], b, None, (-b / 2, b / 2), r.get("status")))
    elif key == "ao2009":
        for r in exp["run"]:
            b = float(r["parameter"]["b_Exit [m]"])
            rings = r["wkt_geometry"].split("), (")[1:]
            walls = [[float(p.split()[0]) for p in ring.strip("()").split(", ")] for ring in rings]
            lo = max(next(xs for xs in walls if min(xs) < 0))
            specs.append((r["run_name"], b, None, (lo, lo + b), r.get("status")))
    else:
        for r in exp["run"]:
            b = float(r["parameter"]["bottleneck_width [m]"])
            specs.append((r["run_name"], b, r["parameter"]["motivation"], (-b / 2, b / 2),
                          r.get("status")))
    return specs


def compact(key):
    """Download one later experiment and keep each walker's first crossing of each line."""
    ds = DATASETS[key]
    blobs = {name: download(f"{ds['base']}/{name}") for name in (ds["zip"], ds["metadata"])}
    meta = json.loads(blobs[ds["metadata"]])
    along, lateral = (2, 1) if ds["axis"] == "y" else (1, 2)
    runs = {}
    with zipfile.ZipFile(io.BytesIO(blobs[ds["zip"]])) as zf:
        members = {os.path.basename(n)[:-4]: n for n in zf.namelist()
                   if n.endswith(".txt") and not n.startswith("__MACOSX")}
        for name, width, motivation, (lo, hi), status in run_specs(key, meta):
            if name not in members:
                continue
            tracks = {}
            for line in io.TextIOWrapper(zf.open(members[name]), encoding="utf-8"):
                parts = line.split()
                if not parts or parts[0].startswith("#"):
                    continue
                pt = (int(float(parts[1])) / ds["fps"],
                      float(parts[2]) * ds["scale"], float(parts[3]) * ds["scale"])
                tracks.setdefault(int(float(parts[0])), []).append(pt)
            lines = {}
            for y0 in ds["lines"]:
                times = []
                for pts in tracks.values():
                    pts.sort()
                    for p1, p2 in zip(pts, pts[1:]):
                        a, b = ds["sign"] * (p1[along] - y0), ds["sign"] * (p2[along] - y0)
                        if a < 0 <= b:
                            f = a / (a - b)
                            side = p1[lateral] + f * (p2[lateral] - p1[lateral])
                            if lo - LATERAL_MARGIN <= side <= hi + LATERAL_MARGIN:
                                times.append(round(p1[0] + f * (p2[0] - p1[0]), 3))
                            break
                lines[repr(y0)] = sorted(times)
            runs[name] = {"width_m": width, "motivation": motivation, "status": status,
                          "tracks": len(tracks), "crossings": lines}
    out = {
        "doi": ds["doi"],
        "files": [{"url": f"{ds['base']}/{n}", "bytes": len(b),
                   "sha256": hashlib.sha256(b).hexdigest()} for n, b in blobs.items()],
        "rule": "first crossing of each line, moving in the experiment's direction, inside the "
                "opening's lateral bounds plus 0.2 m; times in seconds from frame / fps",
        "runs": runs,
    }
    path = COMPACT.format(key)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(f"{key}: {len(runs)} runs -> {path}")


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


def specific(times, width):
    return len(times) / (times[-1] - times[0]) / width


def later_rows():
    """Per-run flows for the later experiments, from their committed crossing times."""
    rows = []
    for key, ds in DATASETS.items():
        with open(COMPACT.format(key), encoding="utf-8") as fh:
            data = json.load(fh)
        for name, run in sorted(data["runs"].items()):
            if run["status"] != "published":
                continue
            b = run["width_m"]
            c = run["crossings"][repr(ds["line"])]
            k = round(len(c) * 0.1)
            mid = c[k:len(c) - k]
            spread = [specific(t, b) for t in run["crossings"].values()]
            row = {
                "dataset": key,
                "run": name,
                "width_m": b,
                "motivation": run["motivation"],
                "tracks": run["tracks"],
                "crossed": len(c),
                "participants_per_metre": round(len(c) / b),
                "span_s": round(c[-1] - c[0], 2),
                "flow_n_over_dt": round(len(c) / (c[-1] - c[0]), 3),
                "specific_flow_n_over_dt": round(specific(c, b), 3),
                "specific_flow_middle_80": round((len(mid) - 1) / (mid[-1] - mid[0]) / b, 3),
                "specific_flow_line_min": round(min(spread), 3),
                "specific_flow_line_max": round(max(spread), 3),
            }
            if row["motivation"] is None:
                del row["motivation"]
            rows.append(row)
    return rows


def through_origin(pts):
    return sum(b * j for b, j in pts) / sum(b * b for b, _ in pts)


def later_signals(rows, rotunde):
    def pick(key, **kw):
        return [r for r in rows if r["dataset"] == key
                and all(r.get(f) == v for f, v in kw.items())]

    def rng(rs, field="specific_flow_n_over_dt"):
        vals = [r[field] for r in rs]
        return min(vals), max(vals)

    eg, ao = pick("eg2006"), pick("ao2009")
    wide = [(r["width_m"], r["flow_n_over_dt"]) for r in eg + ao]
    wide += [(r["width_m"], r["flow_n_over_dt"]) for r in rotunde if r["participants"] == 60]
    slopes = {
        "eg": through_origin([(r["width_m"], r["flow_n_over_dt"]) for r in eg]),
        "ao": through_origin([(r["width_m"], r["flow_n_over_dt"]) for r in ao]),
        "pooled": through_origin(wide),
    }
    sig_wide = {
        "pda_eg_runs": len(eg),
        "pda_eg_specific_flow_min": rng(eg)[0],
        "pda_eg_specific_flow_max": rng(eg)[1],
        "pda_eg_slope_through_origin": round(slopes["eg"], 3),
        "pda_ao_runs": len(ao),
        "pda_ao_specific_flow_min": rng(ao)[0],
        "pda_ao_specific_flow_max": rng(ao)[1],
        "pda_ao_middle_80_min": rng(ao, "specific_flow_middle_80")[0],
        "pda_ao_middle_80_max": rng(ao, "specific_flow_middle_80")[1],
        "pda_ao_slope_through_origin": round(slopes["ao"], 3),
        "pda_pooled_slope_through_origin": round(slopes["pooled"], 3),
    }
    high = [r for r in pick("rotation2018", motivation="high") if r["crossed"] >= 20]
    low = [r for r in pick("rotation2018", motivation="low") if r["crossed"] >= 20]
    ratios = []
    for b in sorted({r["width_m"] for r in high}):
        h = [r["specific_flow_n_over_dt"] for r in high if r["width_m"] == b]
        lo = [r["specific_flow_n_over_dt"] for r in low if r["width_m"] == b]
        ratios.append(sum(h) / len(h) / (sum(lo) / len(lo)))
    sig_motivation = {
        "pda_rotation_n25_runs": len(high) + len(low),
        "pda_rotation_n25_high_min": rng(high)[0],
        "pda_rotation_n25_high_max": rng(high)[1],
        "pda_rotation_n25_low_min": rng(low)[0],
        "pda_rotation_n25_low_max": rng(low)[1],
        "pda_rotation_n25_ratio_min": round(min(ratios), 3),
        "pda_rotation_n25_ratio_max": round(max(ratios), 3),
    }
    return sig_wide, sig_motivation, slopes["pooled"]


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
        for key in DATASETS:
            compact(key)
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
    later = later_rows()
    sig_wide, sig_motivation, pooled = later_signals(later, rows)
    rows_checks.append(check(
        NODES[1], "flow per unit width approximately 1.9 from 0.7 m to 5.0 m", STATED_WIDE_SLOPE,
        pooled, "persons/m/s", 0.1,
        "least squares through the origin on the EG 2006 and AO 2009 runs and the Rotunde "
        "N = 60 runs, J = N / Δt at each opening's middle; Liao et al. read Voronoi flows in "
        "the steady state at the entrance, and include a series the archive does not hold"))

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
        "    The later experiments are read from crossing times kept at fetch, in the same way,",
        "    at each opening's middle (later_sources gives the line). specific_flow_middle_80 is",
        "    (n − 1) / Δt over the middle 80% of crossings, the run's quasi-steady part.",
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
    for node, sig in ((NODES[1], sig_wide), (NODES[2], sig_motivation)):
        lines.append(f"  - node: {node}")
        lines.extend(f"    {k}: {fmt(v)}" for k, v in sig.items())
    lines.append("later_sources:")
    for key, ds in DATASETS.items():
        with open(COMPACT.format(key), encoding="utf-8") as fh:
            files = json.load(fh)["files"]
        lines.append(f"  - dataset: {key}")
        lines.append(f"    doi: \"{ds['doi']}\"")
        lines.append(f"    line: {ds['line']}")
        lines.append(f"    fixture_sha256: \"{sha256(COMPACT.format(key))}\"")
        lines.append("    files:")
        for f in files:
            lines.append(f"      - url: \"{f['url']}\"")
            lines.append(f"        bytes: {f['bytes']}")
            lines.append(f"        sha256: \"{f['sha256']}\"")
    emit_rows(lines, "checks", rows_checks)
    emit_rows(lines, "runs", rows)
    emit_rows(lines, "later_runs", later)

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "ped-dynamics-archive.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
