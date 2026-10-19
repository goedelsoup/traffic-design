"""ngsim-arterial: Intelligent Driver Model parameters fitted to car following on an urban arterial.

Connector for the NGSIM Lankershim Boulevard trajectories (Los Angeles, 16 June 2005, 8:30–9:00,
about 500 m of three- to four-lane signalized arterial; data.transportation.gov dataset 8ect-6jqj,
doi:10.21949/1504477). It cuts the trajectories into car-following segments, a car behind the
same leader in the same lane, and fits the IDM to them by simulating each follower behind its
recorded leader and minimising the error in the gap. It also scores the corpus's two existing
parameter sets, Table I and the ring refit, on the same segments, and compares starts and
stops with no car ahead, as at the front of a queue at a red light, against those behind one.
Writes
$YIDAM_OUT/.yidam/computed/ngsim-arterial.yml. Standard library only; deterministic.

Offline by default. `yidam run` invokes it against the committed fixture, the segments kept at
fetch: per segment, its leader's length, the follower's starting speed, and both cars' smoothed
positions every 0.5 s; and per car trip, its smoothed position every 0.5 s and whether the road
ahead is clear at each. `--fetch` downloads the trajectories again (about 217 MB) and rebuilds the
fixture, for a person to commit as a `refresh:`; `--fetch --csv PATH` rebuilds it from a copy
of the same query already on disk. Neither is run by `yidam run`.

The fixture is derived from NGSIM data licensed CC BY-SA 3.0, and is distributed under that
licence; see the NOTICE beside it.
"""

import csv
import gzip
import hashlib
import json
import math
import os
import random
import sys
import urllib.parse
import urllib.request

FIXTURE = ".yidam/capabilities/fixtures/ngsim-arterial/lankershim-2005"
SEGMENTS = os.path.join(FIXTURE, "segments.json.gz")
TRIPS = os.path.join(FIXTURE, "trips.json.gz")
SOURCE_JSON = os.path.join(FIXTURE, "source.json")
DOI = "10.21949/1504477"
COLUMNS = ("vehicle_id,frame_id,total_frames,global_time,local_x,local_y,v_length,v_class,v_vel,"
           "v_acc,lane_id,o_zone,d_zone,int_id,section_id,direction,movement,preceding,following,"
           "space_headway,time_headway")
QUERY = {"$select": COLUMNS, "$where": "location='lankershim'",
         "$order": "vehicle_id,frame_id", "$limit": "2000000"}
URL = "https://data.transportation.gov/resource/8ect-6jqj.csv?" + urllib.parse.urlencode(QUERY)

NODES = ("model/intelligent-driver-model",
         "finding/idm-urban-arterial-fit",
         "finding/idm-urban-acceleration-braking",
         "finding/idm-red-light-start-stop",
         "finding/idm-reaction-time-arterial-fit")

# ── segmentation, applied at fetch ──────────────────────────────────────────────────────────
# None of these comes from a source; each is a choice of this connector.
FT = 0.3048          # feet to metres; NGSIM positions are in feet, speeds in ft/s
SMOOTH = 5           # positions are averaged over ±5 frames (1.1 s) before anything is read
GAP_MAX = 60.0       # m; beyond this the follower is taken to be driving freely
MIN_LENGTH = 150     # frames (15 s) of uninterrupted following
MOVING = 5.0         # m/s; a segment must reach this speed, so a standing queue is not a segment
CONSISTENT = 1.0     # m; |Δy| and space_headway must agree within this
STEP = 5             # frames between kept samples (0.5 s)

# ── fit, applied by `yidam run` ─────────────────────────────────────────────────────────────
DT = 0.1             # integration step, s (ballistic, leader interpolated linearly)
DELTA = 4            # acceleration exponent, fixed at Table I's value
NAMES = ("v0", "T", "s0", "a", "b")
LOW = (5.0, 0.1, 0.1, 0.1, 0.1)
HIGH = (40.0, 4.0, 8.0, 6.0, 8.0)
# Table I (model/intelligent-driver-model) and the ring refit's example set (the same node).
TABLE_I = (120 / 3.6, 1.6, 2.0, 0.73, 1.67)
RING_REFIT = (50 / 3.6, 0.6, 1.0, 1.5, 3.0)
# Starts for the pooled fit: Table I, and a set in the middle of the urban sources.
STARTS = (TABLE_I, (15.0, 1.2, 2.0, 1.5, 2.0))
STEPS = (5.0, 0.5, 1.0, 0.5, 0.5)
ITERATIONS_POOLED = 200
ITERATIONS_SEGMENT = 150
AT_BOUND = 0.01      # a fitted value within 1% of the range of a bound is counted at the bound
STANDSTILL = 0.05    # m moved in 0.5 s by both cars, for at least STANDSTILL_SAMPLES samples
STANDSTILL_SAMPLES = 4
# Regimes in which a and b show (Treiber & Kesting 2013): a start from standstill, and an
# approach to a standing leader. Each profile fixes one parameter on a grid, refits the other
# four over the segments holding that regime, and reports the error at each grid value.
STAND = 0.5          # m/s; below this a car is standing
CRUISE = 8.0         # m/s; a start ends, and an approach begins, at this speed
GRID_A = (1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 6.0)
GRID_B = (0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0)
ITERATIONS_PROFILE = 100
# Starts and stops with the road ahead clear (no preceding vehicle, or one beyond GAP_MAX), as
# the first car at a red light and on the green, against those behind a car.
CLEAR_AFTER_START = 10   # samples (5 s) past reaching CRUISE that a free start must stay clear
STOP_WINDOW = 20         # samples (10 s) before a stop that a stop is read and fitted over
CLEAR_AFTER_STOP = 4     # samples (2 s) past a stop that a free stop must stay clear
BOOTSTRAP = 2000
SEED = 20050616
ITERATIONS_START = 80
ITERATIONS_STOP = 60
A_HELD = 3.0             # the regime profile's best a, held in the second stop profile
GRID_DELAY = (0.4, 0.8, 1.2)        # s, reaction delay, alone and with temporal anticipation
GRID_AHEAD = (0.2, 0.4, 0.6, 0.8)   # s, leader read ahead (a negative reaction time)


# ── fetch ───────────────────────────────────────────────────────────────────────────────────

def smooth(xs):
    n, out = len(xs), []
    for i in range(n):
        lo, hi = max(0, i - SMOOTH), min(n, i + SMOOTH + 1)
        out.append(sum(xs[lo:hi]) / (hi - lo))
    return out


def speed(xs, i):
    lo, hi = max(0, i - 1), min(len(xs) - 1, i + 1)
    return (xs[hi] - xs[lo]) / (0.1 * (hi - lo))


def segments_from(path):
    """Car-following segments from the trajectory CSV, in a fixed order."""
    frames = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            # The two 15-minute periods share global_time values; global_time − 100·frame_id is
            # constant within a period and tells them apart. Vehicle ids repeat across periods.
            period = int(r["global_time"]) - 100 * int(r["frame_id"])
            frames.setdefault((period, int(r["frame_id"])), {})[int(r["vehicle_id"])] = r

    def valid(x, y):
        if x["v_class"] != "2" or y["v_class"] == "1":   # a car following anything but a motorcycle
            return False
        if x["lane_id"] != y["lane_id"] or x["direction"] != y["direction"]:
            return False
        headway = float(x["space_headway"]) * FT
        if headway - float(y["v_length"]) * FT <= 0:
            return False
        return abs(abs(float(y["local_y"]) - float(x["local_y"])) * FT - headway) <= CONSISTENT

    pairs = {}
    for (period, frame), cars in frames.items():
        for vid, x in cars.items():
            lead = int(x["preceding"])
            if lead and lead in cars and valid(x, cars[lead]):
                pairs.setdefault((period, vid, lead), []).append(frame)

    out = []
    for (period, vid, lead), frs in sorted(pairs.items()):
        frs.sort()
        runs, start = [], 0
        for i in range(1, len(frs) + 1):
            if i == len(frs) or frs[i] != frs[i - 1] + 1:
                runs.append(frs[start:i])
                start = i
        for run in runs:
            rows = [frames[(period, f)] for f in run]
            direction = 1 if float(rows[-1][vid]["local_y"]) >= float(rows[0][vid]["local_y"]) else -1
            xf = smooth([direction * float(r[vid]["local_y"]) * FT for r in rows])
            xl = smooth([direction * float(r[lead]["local_y"]) * FT for r in rows])
            length = float(rows[0][lead]["v_length"]) * FT
            gaps = [b - a - length for a, b in zip(xf, xl)]
            i = 0
            while i < len(rows):
                j = i
                while j < len(rows) and gaps[j] <= GAP_MAX:
                    j += 1
                if j - i >= MIN_LENGTH and max(speed(xf, k) for k in range(i, j)) >= MOVING:
                    keep = range(i, j, STEP)
                    x0 = xf[i]
                    out.append({
                        "period": period, "follower": vid, "leader": lead,
                        "frame": run[i], "lane": int(rows[i][vid]["lane_id"]),
                        "leader_length_cm": round(length * 100),
                        "follower_speed_cms": round(speed(xf, i) * 100),
                        "xf_cm": [round((xf[k] - x0) * 100) for k in keep],
                        "xl_cm": [round((xl[k] - x0) * 100) for k in keep],
                    })
                i = j + 1
    return out


def trips_from(path):
    """Each passenger car's unbroken trip: smoothed positions every 0.5 s, and whether the road
    ahead is clear at each kept sample."""
    rows = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            period = int(r["global_time"]) - 100 * int(r["frame_id"])
            rows.setdefault((period, int(r["vehicle_id"])), []).append(
                (int(r["frame_id"]), float(r["local_y"]) * FT, r["v_class"],
                 int(r["preceding"]), float(r["space_headway"]) * FT))
    out = []
    for (period, vid), trip in sorted(rows.items()):
        trip.sort()
        if trip[0][2] != "2" or len(trip) < 2 * STEP:
            continue
        if any(trip[i + 1][0] != trip[i][0] + 1 for i in range(len(trip) - 1)):
            continue
        direction = 1 if trip[-1][1] >= trip[0][1] else -1
        x = smooth([direction * row[1] for row in trip])
        keep = range(0, len(trip), STEP)
        out.append({
            "period": period, "vehicle": vid, "frame": trip[0][0],
            "x_cm": [round((x[k] - x[0]) * 100) for k in keep],
            "clear": "".join("1" if trip[k][3] == 0 or trip[k][4] > GAP_MAX else "0" for k in keep),
        })
    return out


def fetch(csv_path=None):
    os.makedirs(FIXTURE, exist_ok=True)
    if csv_path is None:
        csv_path = os.path.join(FIXTURE, "download.csv.tmp")
        with urllib.request.urlopen(URL, timeout=1800) as resp, open(csv_path, "wb") as fh:
            while chunk := resp.read(1 << 20):
                fh.write(chunk)
        source = "downloaded"
    else:
        source = "read from a copy of the query on disk"
    with open(csv_path, "rb") as fh:
        body = fh.read()
    rows = body.count(b"\n") - 1
    segs = segments_from(csv_path)
    trips = trips_from(csv_path)
    if csv_path.endswith(".tmp"):
        os.remove(csv_path)
    payload = json.dumps({"segments": segs}, separators=(",", ":"), sort_keys=True).encode()
    with open(SEGMENTS, "wb") as fh:
        fh.write(gzip.compress(payload, compresslevel=9, mtime=0))
    payload = json.dumps({"trips": trips}, separators=(",", ":"), sort_keys=True).encode()
    with open(TRIPS, "wb") as fh:
        fh.write(gzip.compress(payload, compresslevel=9, mtime=0))
    with open(SOURCE_JSON, "w", encoding="utf-8") as fh:
        json.dump({"doi": DOI, "url": URL, "source": source, "bytes": len(body), "rows": rows,
                   "sha256": hashlib.sha256(body).hexdigest(),
                   "note": "The portal's CSV output is not byte-stable across portal updates; "
                           "the row count is the stable check."}, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(f"{rows} rows, {len(segs)} segments -> {SEGMENTS}, {len(trips)} trips -> {TRIPS}")


# ── fit ─────────────────────────────────────────────────────────────────────────────────────

def load():
    with gzip.open(SEGMENTS, "rb") as fh:
        segs = json.loads(fh.read())["segments"]
    out = []
    for s in segs:
        xf = [v / 100 for v in s["xf_cm"]]
        xl = [v / 100 for v in s["xl_cm"]]
        length = s["leader_length_cm"] / 100
        out.append({"xf": xf, "xl": xl, "length": length, "v": s["follower_speed_cms"] / 100,
                    "gap": [b - a - length for a, b in zip(xf, xl)]})
    return segs, out


def simulate(p, seg):
    """Sum of squared gap errors at the kept samples, and their number."""
    v0, t, s0, a, b = p
    xl, gap_obs, length = seg["xl"], seg["gap"], seg["length"]
    x, v, se = seg["xf"][0], seg["v"], 0.0
    root = 2 * math.sqrt(a * b)
    sub = round(0.5 / DT)
    half = 0.5 * DT * DT
    n = len(xl)
    for k in range(n):
        lead = xl[k]
        e = lead - x - length - gap_obs[k]
        se += e * e
        if k + 1 == n:
            break
        vl = (xl[k + 1] - lead) * 2.0
        for _ in range(sub):
            s = lead - x - length
            if s < 0.1:
                s = 0.1
            dyn = v * t + v * (v - vl) / root
            ratio = (s0 + (dyn if dyn > 0 else 0.0)) / s
            w = v / v0
            w *= w
            acc = a * (1 - w * w - ratio * ratio)
            if v + acc * DT < 0:                # stops within the step
                x -= v * v / (2 * acc)
                v = 0.0
            else:
                x += v * DT + acc * half
                v += acc * DT
            lead += vl * DT
    return se, n


def simulate_lagged(p, seg, lag_s, mode):
    """As simulate, with a reaction time. mode "delay" reads the gap, own speed and approach
    rate lag_s late (Treiber, Kesting and Helbing 2006, Eq. 2); "anticipate" also extrapolates
    them (their Eqs. 9-11); "ahead" reads the leader lag_s later than now."""
    v0, t, s0, a, b = p
    xl, gap_obs, length = seg["xl"], seg["gap"], seg["length"]
    x, v, se = seg["xf"][0], seg["v"], 0.0
    root = 2 * math.sqrt(a * b)
    sub = round(0.5 / DT)
    half = 0.5 * DT * DT
    n = len(xl)
    lag = int(lag_s / DT + 1e-9)
    beta = lag_s / DT - lag
    hs, hv, hdv, hacc = [], [], [], []
    acc = 0.0
    end = 0.5 * (n - 1)
    for k in range(n):
        e = xl[k] - x - length - gap_obs[k]
        se += e * e
        if k + 1 == n:
            break
        vl = (xl[k + 1] - xl[k]) * 2.0
        for j in range(sub):
            if mode == "ahead":
                at = 0.5 * k + j * DT + lag_s
                if at >= end:
                    vla = (xl[-1] - xl[-2]) * 2.0
                    lead = xl[-1] + vla * (at - end)
                else:
                    i = int(at / 0.5)
                    vla = (xl[i + 1] - xl[i]) * 2.0
                    lead = xl[i] + vla * (at - 0.5 * i)
                s, vv, dv = lead - x - length, v, v - vla
            else:
                hs.append(xl[k] + vl * j * DT - x - length)
                hv.append(v)
                hdv.append(v - vl)
                hacc.append(acc)
                m = len(hs) - 1
                i0, i1 = max(0, m - lag), max(0, m - lag - 1)
                s = (1 - beta) * hs[i0] + beta * hs[i1]
                vv = (1 - beta) * hv[i0] + beta * hv[i1]
                dv = (1 - beta) * hdv[i0] + beta * hdv[i1]
                if mode == "anticipate":
                    s -= lag_s * dv
                    vv = max(0.0, vv + lag_s * ((1 - beta) * hacc[i0] + beta * hacc[i1]))
            if s < 0.1:
                s = 0.1
            dyn = vv * t + vv * dv / root
            ratio = (s0 + (dyn if dyn > 0 else 0.0)) / s
            w = vv / v0
            w *= w
            acc = a * (1 - w * w - ratio * ratio)
            if v + acc * DT < 0:                # stops within the step
                x -= v * v / (2 * acc)
                v, acc = 0.0, 0.0
            else:
                x += v * DT + acc * half
                v += acc * DT
    return se, n


def rmse_lagged(p, segs, lag_s, mode):
    p, se, n = clip(p), 0.0, 0
    for seg in segs:
        e, k = simulate_lagged(p, seg, lag_s, mode)
        se += e
        n += k
    return math.sqrt(se / n)


def clip(p):
    return tuple(min(HIGH[i], max(LOW[i], p[i])) for i in range(5))


def rmse(p, segs):
    p, se, n = clip(p), 0.0, 0
    for seg in segs:
        e, k = simulate(p, seg)
        se += e
        n += k
    return math.sqrt(se / n)


def simplex(f, x0, steps, iterations):
    n = len(x0)
    pts = [list(x0)] + [[x0[j] + (steps[j] if j == i else 0) for j in range(n)] for i in range(n)]
    vals = [f(p) for p in pts]
    for _ in range(iterations):
        order = sorted(range(n + 1), key=lambda i: vals[i])
        pts, vals = [pts[i] for i in order], [vals[i] for i in order]
        c = [sum(p[j] for p in pts[:-1]) / n for j in range(n)]
        xr = [c[j] + (c[j] - pts[-1][j]) for j in range(n)]
        fr = f(xr)
        if fr < vals[0]:
            xe = [c[j] + 2 * (c[j] - pts[-1][j]) for j in range(n)]
            fe = f(xe)
            pts[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            pts[-1], vals[-1] = xr, fr
        else:
            xc = [c[j] + 0.5 * (pts[-1][j] - c[j]) for j in range(n)]
            fc = f(xc)
            if fc < vals[-1]:
                pts[-1], vals[-1] = xc, fc
            else:
                for i in range(1, n + 1):
                    pts[i] = [pts[0][j] + 0.5 * (pts[i][j] - pts[0][j]) for j in range(n)]
                    vals[i] = f(pts[i])
    i = min(range(n + 1), key=lambda i: vals[i])
    return pts[i], vals[i]


def nelder_mead(f, x0, iterations):
    p, v = simplex(f, x0, STEPS, iterations)
    return clip(p), v


def profile(segs, fixed, grid, start):
    """Error at each value of parameter `fixed`, the other four refitted from `start`."""
    free = [i for i in range(5) if i != fixed]

    def full(g, q):
        p = [0.0] * 5
        p[fixed] = g
        for k, i in enumerate(free):
            p[i] = q[k]
        return clip(p)

    out = []
    for g in grid:
        q, v = simplex(lambda q: rmse(full(g, q), segs), [start[i] for i in free],
                       [STEPS[i] for i in free], ITERATIONS_PROFILE)
        out.append((g, v, full(g, q)))
    return out


def speeds_of(x):
    return [(x[k + 1] - x[k]) / 0.5 for k in range(len(x) - 1)]


def starts(seg):
    """Starts from standstill to CRUISE: (mean acceleration, peak 0.5 s acceleration) each."""
    v, out, i = speeds_of(seg["xf"]), [], 0
    while i < len(v):
        if v[i] >= STAND:
            i += 1
            continue
        j = i
        while j < len(v) and v[j] < STAND:
            j += 1
        k = j
        while k < len(v) and STAND <= v[k] < CRUISE:
            k += 1
        if j < len(v) and k < len(v) and v[k] >= CRUISE:
            acc = [(v[m + 1] - v[m]) / 0.5 for m in range(max(0, j - 1), k)]
            out.append((CRUISE / ((k - j + 1) * 0.5), max(acc)))
        i = k + 1
    return out


def approaches(seg):
    """Stops from CRUISE behind a leader that stands during the approach: (mean deceleration
    over the braking distance, peak 0.5 s deceleration) each."""
    v, vl, out, i = speeds_of(seg["xf"]), speeds_of(seg["xl"]), [], 0
    while i < len(v):
        if v[i] < CRUISE:
            i += 1
            continue
        j = i
        while j < len(v) and v[j] >= STAND:
            j += 1
        if j < len(v) and min(vl[i:j + 1]) < STAND:
            b = max(k for k in range(i, j) if v[k] >= CRUISE)
            dist = max(0.5, seg["xf"][j] - seg["xf"][b])
            dec = [(v[m] - v[m + 1]) / 0.5 for m in range(b, j)]
            out.append((v[b] * v[b] / (2 * dist), max(dec)))
        i = j + 1
    return out


def load_trips():
    with gzip.open(TRIPS, "rb") as fh:
        trips = json.loads(fh.read())["trips"]
    return [{"x": [v / 100 for v in t["x_cm"]], "clear": [c == "1" for c in t["clear"]]}
            for t in trips]


def trip_events(trip):
    """A trip's starts and stops, each with its window of positions and whether the road ahead
    was clear throughout it."""
    x, clear = trip["x"], trip["clear"]
    v = speeds_of(x)
    found, i = [], 0
    while i < len(v):
        if v[i] >= STAND:
            i += 1
            continue
        j = i
        while j < len(v) and v[j] < STAND:
            j += 1
        k = j
        while k < len(v) and STAND <= v[k] < CRUISE:
            k += 1
        if j < len(v) and k < len(v) and v[k] >= CRUISE and j - i >= 2:
            end = min(len(x) - 1, k + CLEAR_AFTER_START)
            acc = [(v[m + 1] - v[m]) / 0.5 for m in range(j - 1, k)]
            found.append({"kind": "start", "free": all(clear[j - 1:end + 1]), "x": x[j - 1:end + 1],
                          "mean": CRUISE / ((k - j + 1) * 0.5), "peak": max(acc)})
        i = k + 1
    i = 0
    while i < len(v):
        if v[i] < CRUISE:
            i += 1
            continue
        j = i
        while j < len(v) and v[j] >= STAND:
            j += 1
        if j < len(v):
            b = max(m for m in range(i, j) if v[m] >= CRUISE)
            lo, end = max(i, j - STOP_WINDOW), min(len(x) - 1, j + CLEAR_AFTER_STOP)
            dist = max(0.5, x[j] - x[b])
            dec = [(v[m] - v[m + 1]) / 0.5 for m in range(b, j)]
            found.append({"kind": "stop", "free": all(clear[lo:end + 1]), "x": x[lo:end + 1],
                          "rest": x[j], "mean": v[b] * v[b] / (2 * dist), "peak": max(dec)})
        i = j + 1
    return found


def free_start(a, v0, ev):
    """Squared position error of the free-road IDM from rest, and the sample count."""
    x = ev["x"]
    pos, v, se = x[0], 0.0, 0.0
    sub = round(0.5 / DT)
    for k in range(len(x)):
        e = pos - x[k]
        se += e * e
        for _ in range(sub):
            w = v / v0
            w *= w
            acc = a * (1 - w * w)
            pos += v * DT + 0.5 * acc * DT * DT
            v += acc * DT
    return se, len(x)


def red_stop(v0, a, b, t, s0, ev):
    """Squared position error of the IDM meeting a standing obstacle s0 beyond where the car
    came to rest, from the window's first sample, and the sample count."""
    x = ev["x"]
    pos, v, se = x[0], (x[1] - x[0]) / 0.5, 0.0
    obstacle = ev["rest"] + s0
    root = 2 * math.sqrt(a * b)
    sub = round(0.5 / DT)
    for k in range(len(x)):
        e = pos - x[k]
        se += e * e
        for _ in range(sub):
            s = max(0.1, obstacle - pos)
            dyn = v * t + v * v / root
            ratio = (s0 + dyn) / s
            w = v / v0
            w *= w
            acc = a * (1 - w * w - ratio * ratio)
            if v + acc * DT < 0:
                pos -= v * v / (2 * acc)
                v = 0.0
            else:
                pos += v * DT + 0.5 * acc * DT * DT
                v += acc * DT
    return se, len(x)


def pooled_rmse(f, events):
    se = n = 0
    for ev in events:
        a, b = f(ev)
        se, n = se + a, n + b
    return math.sqrt(se / n)


def bounded(value, i):
    return min(HIGH[i], max(LOW[i], value))


def median_difference(free, led, key, rng):
    """Free median less led median, and its 95% bootstrap interval."""
    xs, ys = [e[key] for e in free], [e[key] for e in led]
    diffs = []
    for _ in range(BOOTSTRAP):
        diffs.append(quantile([rng.choice(xs) for _ in xs], 0.5)
                     - quantile([rng.choice(ys) for _ in ys], 0.5))
    return quantile(xs, 0.5) - quantile(ys, 0.5), quantile(diffs, 0.025), quantile(diffs, 0.975)


def quantile(xs, q):
    xs = sorted(xs)
    if not xs:
        return None
    pos = q * (len(xs) - 1)
    lo = math.floor(pos)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)


def at_bound(value, i):
    span = HIGH[i] - LOW[i]
    return value <= LOW[i] + AT_BOUND * span or value >= HIGH[i] - AT_BOUND * span


def standstill_gaps(segs):
    """Gaps where both cars stand for at least STANDSTILL_SAMPLES consecutive samples."""
    out = []
    for seg in segs:
        xf, xl, run = seg["xf"], seg["xl"], []
        for k in range(1, len(xf)):
            if abs(xf[k] - xf[k - 1]) < STANDSTILL and abs(xl[k] - xl[k - 1]) < STANDSTILL:
                run.append(seg["gap"][k])
            else:
                if len(run) >= STANDSTILL_SAMPLES:
                    out.append(sorted(run)[len(run) // 2])
                run = []
        if len(run) >= STANDSTILL_SAMPLES:
            out.append(sorted(run)[len(run) // 2])
    return out


def r(x, n=3):
    return None if x is None else round(x, n)


def require_nodes():
    graph = os.environ.get("YIDAM_GRAPH")
    if not graph:
        raise SystemExit("ngsim-arterial: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    with open(graph, encoding="utf-8") as fh:
        text = fh.read()
    for node in NODES:
        if node not in text:
            raise SystemExit(f"ngsim-arterial: {node} is not in the resolved corpus")


def fmt(value):
    if value is None:
        return "null"
    if isinstance(value, str):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return repr(value)


def main():
    args = sys.argv[1:]
    if args[:1] == ["--fetch"]:
        fetch(args[args.index("--csv") + 1] if "--csv" in args else None)
        return
    require_nodes()
    raw, segs = load()
    with open(SOURCE_JSON, encoding="utf-8") as fh:
        source = json.load(fh)

    seconds = sum(0.5 * (len(s["xf"]) - 1) for s in segs)
    speeds = [(s["xf"][k + 1] - s["xf"][k]) / 0.5 for s in segs for k in range(len(s["xf"]) - 1)]
    standing = standstill_gaps(segs)

    table_i = rmse(TABLE_I, segs)
    ring = rmse(RING_REFIT, segs)
    pooled = [nelder_mead(lambda p: rmse(p, segs), start, ITERATIONS_POOLED) for start in STARTS]
    best, best_rmse = min(pooled, key=lambda pv: pv[1])

    fits = [nelder_mead(lambda p, s=s: rmse(p, [s]), best, ITERATIONS_SEGMENT) for s in segs]
    per = {}
    for i, name in enumerate(NAMES):
        free = [f[0][i] for f in fits if not at_bound(f[0][i], i)]
        per[name] = {"at_bound": len(fits) - len(free),
                     "p10": r(quantile(free, 0.1)), "median": r(quantile(free, 0.5)),
                     "p90": r(quantile(free, 0.9))}
    seg_rmse = [f[1] for f in fits]
    # How far the pooled fit's start moves it: the spread between the two starts' results.
    spread = {name: r(abs(pooled[0][0][i] - pooled[1][0][i])) for i, name in enumerate(NAMES)}

    starting = [s for s in segs if starts(s)]
    approaching = [s for s in segs if approaches(s)]
    start_events = [e for s in segs for e in starts(s)]
    approach_events = [e for s in segs for e in approaches(s)]
    profile_a = profile(starting, 3, GRID_A, best)
    profile_b = profile(approaching, 4, GRID_B, best)
    best_a = min(profile_a, key=lambda row: row[1])
    best_b = min(profile_b, key=lambda row: row[1])

    trips = load_trips()
    events = [e for t in trips for e in trip_events(t)]
    groups = {(kind, free): [e for e in events if e["kind"] == kind and e["free"] == free]
              for kind in ("start", "stop") for free in (True, False)}
    rng = random.Random(SEED)
    contrasts = {(kind, key): median_difference(groups[(kind, True)], groups[(kind, False)], key, rng)
                 for kind in ("start", "stop") for key in ("mean", "peak")}
    start_fits = []
    for ev in groups[("start", True)]:
        q, e = simplex(lambda q: pooled_rmse(lambda ev_: free_start(bounded(q[0], 3), bounded(q[1], 0), ev_), [ev]),
                       [2.0, 10.0], [1.0, 3.0], ITERATIONS_START)
        start_fits.append((bounded(q[0], 3), bounded(q[1], 0), e))
    start_a = [f[0] for f in start_fits if not at_bound(f[0], 3)]
    free_stops = groups[("stop", True)]
    stop_profile, stop_held = [], []
    for g in GRID_B:
        q, e = simplex(lambda q: pooled_rmse(lambda ev: red_stop(bounded(q[0], 0), bounded(q[1], 3), g,
                                                                 best[1], best[2], ev), free_stops),
                       [20.0, 3.0], [3.0, 0.5], ITERATIONS_STOP)
        stop_profile.append((g, e, bounded(q[0], 0), bounded(q[1], 3)))
        q, e = simplex(lambda q: pooled_rmse(lambda ev: red_stop(bounded(q[0], 0), A_HELD, g,
                                                                 best[1], best[2], ev), free_stops),
                       [20.0], [3.0], ITERATIONS_STOP)
        stop_held.append((g, e, bounded(q[0], 0)))
    stop_best = min(stop_profile, key=lambda row: row[1])

    reaction = []
    for mode, grid in (("delay", GRID_DELAY), ("anticipate", GRID_DELAY), ("ahead", GRID_AHEAD)):
        for g in grid:
            held = rmse_lagged(best, segs, g, mode)
            q, e = simplex(lambda q: rmse_lagged(q, segs, g, mode), list(best), STEPS, ITERATIONS_PROFILE)
            reaction.append((mode, g, held, e, clip(q)))
    by = {(row[0], row[1]): row for row in reaction}
    ahead_best = min((row for row in reaction if row[0] == "ahead"), key=lambda row: row[3])
    held_best = min(stop_held, key=lambda row: row[1])

    lines = [
        "format_version: 1",
        "method:",
        "  connector: .yidam/capabilities/ngsim-arterial.py",
        "  source:",
        f"    doi: \"{DOI}\"",
        f"    url: {fmt(source['url'])}",
        f"    rows: {source['rows']}",
        f"    bytes: {source['bytes']}",
        f"    sha256: \"{source['sha256']}\"",
        f"  fixture_sha256: \"{hashlib.sha256(open(SEGMENTS, 'rb').read()).hexdigest()}\"",
        "  rule: |",
        "    NGSIM Lankershim Boulevard, both 15-minute periods. A segment is an uninterrupted run",
        "    of frames in which a car (class 2) has the same leader, not a motorcycle, in the same",
        "    lane and direction, with the recorded space headway within 1 m of the positions'",
        "    separation, a bumper-to-bumper gap of at most 60 m, lasting at least 15 s and reaching",
        "    5 m/s. Positions are averaged over ±5 frames and kept every 0.5 s.",
        "    Each follower is simulated from its recorded position and speed behind its recorded",
        "    leader (linear between samples) with the Intelligent Driver Model, δ = 4 and s1 = 0,",
        "    ballistic update at 0.1 s. The error is the root mean square of the gap error at",
        "    the kept samples. The pooled fit minimises it over all segments together (Nelder–Mead",
        "    from Table I and from v0 15 m/s, T 1.2 s, s0 2 m, a 1.5, b 2.0; the better result is",
        "    kept). Each segment is then fitted alone from the pooled result; its quantiles leave",
        "    out values within 1% of a bound, whose count is given. Bounds: v0 5–40 m/s,",
        "    T 0.1–4 s, s0 0.1–8 m, a 0.1–6 m/s², b 0.1–8 m/s². Standstill gaps are the median",
        "    gap over runs of at least 2 s in which neither car moves 5 cm in 0.5 s.",
        "    Regimes: a start is a run from below 0.5 m/s to 8 m/s; an approach is a run from",
        "    8 m/s to below 0.5 m/s during which the leader stands at some sample. The a profile",
        "    fixes a on a grid and refits v0, T, s0 and b over the segments holding a start",
        "    (Nelder–Mead, 100 iterations, from the pooled result); the b profile does the same",
        "    for b over the segments holding an approach. Observed accelerations are from the",
        "    smoothed positions: a start's mean is 8 m/s over its duration, an approach's is",
        "    v²/2d over its braking distance, and each peak is the largest 0.5 s change.",
        "    Free road: over each passenger car's unbroken trip, a start or stop is free when no",
        "    preceding vehicle is within 60 m (space headway) from the last standing sample to",
        "    5 s past 8 m/s, or from up to 10 s before a stop to 2 s after it; led otherwise. The",
        "    free-minus-led difference of medians has a 95% bootstrap interval (2,000 resamples,",
        "    seed 20050616). Each free start is fitted alone with the free-road IDM from rest,",
        "    a and v0 free (Nelder–Mead, 80 iterations). The free stops are fitted together with",
        "    a standing obstacle s0 beyond where each car came to rest, T and s0 at the pooled",
        "    best, over up to 10 s before the stop: b on the grid with v0 and a refitted, and",
        "    with a held at 3 (60 iterations each).",
        "    Reaction time: the pooled fit is rerun with the follower's gap, own speed and",
        "    approach rate read τ late, linear between 0.1 s steps (delay); with them then",
        "    extrapolated as s − τΔv and v + τv̇ (anticipate); or with the leader's position and",
        "    speed read θ later than now, at its last speed past the record's end (ahead). At each",
        "    point the error is given with the pooled parameters held, and with all five refitted",
        "    over all segments (Nelder–Mead, 100 iterations, from the pooled result).",
        "signals:",
        f"  - node: {NODES[0]}",
        f"    ngsim_arterial_segments: {len(segs)}",
        f"    ngsim_arterial_pooled_v0_kmh: {round(best[0] * 3.6, 1)}",
        f"    ngsim_arterial_pooled_t_s: {r(best[1], 2)}",
        f"    ngsim_arterial_pooled_s0_m: {r(best[2], 2)}",
        f"    ngsim_arterial_pooled_a: {r(best[3], 2)}",
        f"    ngsim_arterial_pooled_b: {r(best[4], 2)}",
        f"    ngsim_arterial_rmse_pooled_m: {r(best_rmse, 2)}",
        f"    ngsim_arterial_rmse_table_i_m: {r(table_i, 2)}",
        f"    ngsim_arterial_rmse_ring_refit_m: {r(ring, 2)}",
        f"  - node: {NODES[1]}",
        f"    ngsim_arterial_seconds: {round(seconds)}",
        f"    ngsim_arterial_follower_speed_p50_kmh: {round(quantile(speeds, 0.5) * 3.6, 1)}",
        f"    ngsim_arterial_follower_speed_p95_kmh: {round(quantile(speeds, 0.95) * 3.6, 1)}",
        f"    ngsim_arterial_follower_speed_max_kmh: {round(max(speeds) * 3.6, 1)}",
        f"    ngsim_arterial_standing_share: {r(sum(v < 0.5 for v in speeds) / len(speeds))}",
        f"    ngsim_arterial_standstill_runs: {len(standing)}",
        f"    ngsim_arterial_standstill_gap_p50_m: {r(quantile(standing, 0.5), 2)}",
        f"    ngsim_arterial_segment_rmse_p50_m: {r(quantile(seg_rmse, 0.5), 2)}",
        f"  - node: {NODES[2]}",
        f"    ngsim_arterial_starts: {len(start_events)}",
        f"    ngsim_arterial_approaches: {len(approach_events)}",
        f"    ngsim_arterial_profile_a_best: {best_a[0]}",
        f"    ngsim_arterial_profile_b_best: {best_b[0]}",
        f"    ngsim_arterial_start_mean_acc_p50: {r(quantile([e[0] for e in start_events], 0.5), 2)}",
        f"    ngsim_arterial_start_peak_acc_p50: {r(quantile([e[1] for e in start_events], 0.5), 2)}",
        f"    ngsim_arterial_approach_mean_dec_p50: {r(quantile([e[0] for e in approach_events], 0.5), 2)}",
        f"    ngsim_arterial_approach_peak_dec_p50: {r(quantile([e[1] for e in approach_events], 0.5), 2)}",
        f"  - node: {NODES[3]}",
        f"    ngsim_arterial_free_starts: {len(groups[('start', True)])}",
        f"    ngsim_arterial_led_starts: {len(groups[('start', False)])}",
        f"    ngsim_arterial_free_stops: {len(free_stops)}",
        f"    ngsim_arterial_led_stops: {len(groups[('stop', False)])}",
        f"    ngsim_arterial_free_start_mean_acc_p50: {r(quantile([e['mean'] for e in groups[('start', True)]], 0.5), 2)}",
        f"    ngsim_arterial_led_start_mean_acc_p50: {r(quantile([e['mean'] for e in groups[('start', False)]], 0.5), 2)}",
        f"    ngsim_arterial_free_stop_mean_dec_p50: {r(quantile([e['mean'] for e in free_stops], 0.5), 2)}",
        f"    ngsim_arterial_led_stop_mean_dec_p50: {r(quantile([e['mean'] for e in groups[('stop', False)]], 0.5), 2)}",
        f"    ngsim_arterial_free_start_a_p50: {r(quantile(start_a, 0.5), 2)}",
        f"    ngsim_arterial_red_stop_b_best: {stop_best[0]}",
        f"    ngsim_arterial_red_stop_b_best_a_held: {held_best[0]}",
        f"  - node: {NODES[4]}",
        f"    ngsim_arterial_delay_rmse_0_4_m: {r(by[('delay', 0.4)][3], 2)}",
        f"    ngsim_arterial_delay_rmse_0_8_m: {r(by[('delay', 0.8)][3], 2)}",
        f"    ngsim_arterial_delay_rmse_1_2_m: {r(by[('delay', 1.2)][3], 2)}",
        f"    ngsim_arterial_anticipate_rmse_0_8_m: {r(by[('anticipate', 0.8)][3], 2)}",
        f"    ngsim_arterial_delay_held_rmse_0_4_m: {r(by[('delay', 0.4)][2], 2)}",
        f"    ngsim_arterial_ahead_best_s: {ahead_best[1]}",
        f"    ngsim_arterial_ahead_best_rmse_m: {r(ahead_best[3], 2)}",
        f"    ngsim_arterial_ahead_best_t_s: {r(ahead_best[4][1], 2)}",
        "pooled:",
    ]
    for (p, e), start in zip(pooled, STARTS):
        lines.append(f"  - start: [{', '.join(str(r(v)) for v in start)}]")
        lines.extend(f"    {n}: {r(p[i])}" for i, n in enumerate(NAMES))
        lines.append(f"    rmse_m: {r(e)}")
    lines.append("pooled_start_spread:")
    lines.extend(f"  {n}: {v}" for n, v in spread.items())
    lines.append("scored:")
    lines.append(f"  table_i_rmse_m: {r(table_i)}")
    lines.append(f"  ring_refit_rmse_m: {r(ring)}")
    lines.append("per_segment:")
    for n in NAMES:
        lines.append(f"  {n}:")
        lines.extend(f"    {k}: {fmt(v)}" for k, v in per[n].items())
    lines.append(f"  rmse_m_p10: {r(quantile(seg_rmse, 0.1))}")
    lines.append(f"  rmse_m_p50: {r(quantile(seg_rmse, 0.5))}")
    lines.append(f"  rmse_m_p90: {r(quantile(seg_rmse, 0.9))}")
    lines.append("standstill_gaps_m:")
    for q in (0.1, 0.5, 0.9):
        lines.append(f"  p{round(q * 100)}: {r(quantile(standing, q), 2)}")
    lines.append("regimes:")
    for name, events, holding in (("starts", start_events, starting),
                                  ("approaches", approach_events, approaching)):
        lines.append(f"  {name}:")
        lines.append(f"    events: {len(events)}")
        lines.append(f"    segments: {len(holding)}")
        for k, label in ((0, "mean"), (1, "peak")):
            for q in (0.1, 0.5, 0.9):
                lines.append(f"    {label}_p{round(q * 100)}: {r(quantile([e[k] for e in events], q), 2)}")
    for name, rows in (("profile_a", profile_a), ("profile_b", profile_b)):
        lines.append(f"  {name}:")
        for g, e, p in rows:
            lines.append(f"    - {NAMES[3 if name == 'profile_a' else 4]}: {g}")
            lines.append(f"      rmse_m: {r(e)}")
            lines.extend(f"      {n}: {r(p[i])}" for i, n in enumerate(NAMES)
                         if n != NAMES[3 if name == 'profile_a' else 4])

    lines.append("reaction:")
    for mode, g, held, e, q in reaction:
        lines.append(f"  - {{mode: {mode}, s: {g}, rmse_held_m: {r(held)}, rmse_m: {r(e)}, "
                     + ", ".join(f"{n}: {r(q[i])}" for i, n in enumerate(NAMES)) + "}")

    lines.append("free_road:")
    for kind in ("start", "stop"):
        for free in (True, False):
            group = groups[(kind, free)]
            lines.append(f"  {'free' if free else 'led'}_{kind}s:")
            lines.append(f"    events: {len(group)}")
            for key in ("mean", "peak"):
                for q in (0.1, 0.5, 0.9):
                    lines.append(f"    {key}_p{round(q * 100)}: {r(quantile([e[key] for e in group], q), 2)}")
        for key in ("mean", "peak"):
            d, lo, hi = contrasts[(kind, key)]
            lines.append(f"  {kind}_{key}_free_less_led: {{median: {r(d, 2)}, ci95: [{r(lo, 2)}, {r(hi, 2)}]}}")
    lines.append("  free_start_fits:")
    lines.append(f"    fits: {len(start_fits)}")
    lines.append(f"    a_at_bound: {len(start_fits) - len(start_a)}")
    for q in (0.1, 0.5, 0.9):
        lines.append(f"    a_p{round(q * 100)}: {r(quantile(start_a, q), 2)}")
    lines.append(f"    v0_p50: {r(quantile([f[1] for f in start_fits], 0.5), 2)}")
    lines.append(f"    rmse_m_p50: {r(quantile([f[2] for f in start_fits], 0.5), 2)}")
    lines.append("  red_stop_profile:")
    for g, e, v0, a in stop_profile:
        lines.append(f"    - b: {g}")
        lines.append(f"      rmse_m: {r(e)}")
        lines.append(f"      v0: {r(v0)}")
        lines.append(f"      a: {r(a)}")
        lines.append(f"      sqrt_ab: {r(math.sqrt(a * g))}")
    lines.append("  red_stop_profile_a_held:")
    for g, e, v0 in stop_held:
        lines.append(f"    - b: {g}")
        lines.append(f"      rmse_m: {r(e)}")
        lines.append(f"      v0: {r(v0)}")

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "ngsim-arterial.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
