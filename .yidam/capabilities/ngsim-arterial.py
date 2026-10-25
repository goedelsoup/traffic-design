"""ngsim-arterial: Intelligent Driver Model parameters fitted to car following on an urban arterial.

Connector for the NGSIM Lankershim Boulevard trajectories (Los Angeles, 16 June 2005, 8:30–9:00,
about 500 m of three- to four-lane signalized arterial; data.transportation.gov dataset 8ect-6jqj,
doi:10.21949/1504477). It cuts the trajectories into car-following segments, a car behind the
same leader in the same lane, and fits the IDM to them by simulating each follower behind its
recorded leader and minimising the error in the gap. It also scores the corpus's two existing
parameter sets, Table I and the ring refit, on the same segments, and compares starts and
stops with no car ahead, as at the front of a queue at a red light, against those behind one,
and reads queue discharge headways at the intersections' entry lines by queue position, with
what lay past each line for the queues' heads.
Writes
$YIDAM_OUT/.yidam/computed/ngsim-arterial.yml. Standard library only; deterministic.

Offline by default. `yidam run` invokes it against the committed fixture, the segments kept at
fetch: per segment, its leader's length, the follower's starting speed, and both cars' smoothed
positions every 0.5 s; and per car trip, its smoothed position every 0.5 s and whether the road
ahead is clear at each; and per crossing of an intersection's entry line, its front and rear
times, lane, movement, class and last stand before it. `--fetch` downloads the trajectories again (about 217 MB) and rebuilds the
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
CROSSINGS = os.path.join(FIXTURE, "crossings.json.gz")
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
         "finding/idm-reaction-time-arterial-fit",
         "finding/lankershim-queue-discharge",
         "finding/lankershim-queue-start-wave",
         "finding/lankershim-signal-cycle")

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
# Queue discharge: lines and stands are read at fetch, queues in the step.
QUEUE_DIRECTIONS = (2, 4)  # northbound and southbound along Lankershim
LINE_ENTRIES = 100         # entries an intersection zone needs for its line to be kept
LINE_UPSTREAM = 30.0       # m of tracked road a line needs behind it
HALT_AFTER = 100           # frames (10 s) past the line in which a car that stands is flagged
PLACE_MATCH = 10           # frames (1 s) between a stop's rest and a crossing's last stand
TRIP_END = 2               # kept samples (1 s) after rest within which a trip's end is counted
THROUGH_LANES = (1, 2, 3, 4, 5)
HEAD_NEAR = 10.0           # m; a queue's head stands within this of the line
HEAD_STAND = 3.0           # s it must stand
HEAD_GO = 15.0             # s from moving off to crossing
FOLLOW_GO = 5.0            # s; each car moves off within this of the one ahead
SAT_FROM = 4               # saturation headway from this queue position on, as Kentucky counted
WAVE_MIN = 4               # vehicles a queue needs for its start wave to be read
RELEASED = 15              # cars in the model's released queue
RELEASE_DT = 0.01          # s, the released queue's integration step
RELEASE_HOLDS = (0.4, 0.8, 1.2)  # s a released car is held after the car ahead moves off
POSITION_CI = range(2, 9)  # queue positions whose mean headway gets a bootstrap interval
HEAD_AFTER = (5, 10, 15)   # s after a queue head's front crosses its line that its speed is read
# Signal cycle: one length for all lines, read from the queue heads' move-offs.
CYCLE_GRID = tuple(90 + 0.05 * i for i in range(401))   # s, 90-110
CYCLE_CHECK = tuple(range(60, 151, 10))                 # s, the same statistic at other lengths
ONSET_BAND = (0.1, 0.9)    # a line's band: these quantiles of its heads' deviation from onset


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


def moving_speed(xs, i):
    """Speed over ±SMOOTH frames of already smoothed positions, m/s."""
    lo, hi = max(0, i - SMOOTH), min(len(xs) - 1, i + SMOOTH)
    return (xs[hi] - xs[lo]) / (0.1 * (hi - lo))


def crossings_from(path):
    """Each northbound or southbound vehicle's crossing of each intersection's entry line, with
    its last stand before it. The line is the median position at which vehicles first enter the
    intersection's zone; positions are in metres along the direction of travel."""
    rows = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            period = int(r["global_time"]) - 100 * int(r["frame_id"])
            rows.setdefault((period, int(r["vehicle_id"])), []).append(
                (int(r["frame_id"]), float(r["local_y"]) * FT, int(r["lane_id"]), int(r["int_id"]),
                 int(r["direction"]), int(r["movement"]), int(r["v_class"]), float(r["v_length"]) * FT))
    trips, entries, reach = [], {}, {}
    for key, trip in sorted(rows.items()):
        trip.sort()
        if any(trip[i + 1][0] != trip[i][0] + 1 for i in range(len(trip) - 1)):
            continue
        d = trip[0][4]
        if d not in QUEUE_DIRECTIONS:
            continue
        sign = 1 if d == 2 else -1
        trips.append((key, trip, sign))
        for i in range(1, len(trip)):
            if trip[i - 1][3] == 0 and trip[i][3] != 0:
                entries.setdefault((d, trip[i][3]), []).append(sign * trip[i][1])
        lo, hi = reach.get(d, (math.inf, -math.inf))
        reach[d] = (min(lo, min(sign * row[1] for row in trip)), max(hi, max(sign * row[1] for row in trip)))
    lines = {k: quantile(v, 0.5) for k, v in sorted(entries.items())
             if len(v) >= LINE_ENTRIES and quantile(v, 0.5) - reach[k[0]][0] >= LINE_UPSTREAM}
    out = []
    for (period, vid), trip, sign in trips:
        d = trip[0][4]
        y = smooth([sign * row[1] for row in trip])
        v = [moving_speed(y, i) for i in range(len(y))]
        length = trip[0][7]
        for (dd, ii), line in lines.items():
            if dd != d:
                continue
            i = next((i for i in range(1, len(y)) if y[i - 1] < line <= y[i]), None)
            if i is None:
                continue
            front = trip[i - 1][0] + (line - y[i - 1]) / (y[i] - y[i - 1])
            m = next((m for m in range(i, len(y)) if y[m - 1] < line + length <= y[m]), None)
            if m is None:
                continue
            rear = trip[m - 1][0] + (line + length - y[m - 1]) / (y[m] - y[m - 1])
            lane = next((trip[j][2] for j in range(i, -1, -1) if trip[j][3] == 0 and trip[j][2] > 0), 0)
            stand = None
            j = i
            while j > 0 and v[j] >= STAND:
                j -= 1
            if v[j] < STAND:
                k = j
                while k > 0 and v[k] < STAND:
                    k -= 1
                stand = [trip[k][0] * 10, trip[j][0] * 10, round((line - y[j]) * 100), trip[j][2]]
            after = v[i:i + HALT_AFTER]
            out.append({
                "period": period, "vehicle": vid, "direction": d, "intersection": ii,
                "lane": lane, "movement": trip[i][5], "class": trip[0][6],
                "length_cm": round(length * 100),
                "front_cs": round(front * 10), "rear_cs": round(rear * 10),
                "speed_cms": round(v[i] * 100), "halts": int(min(after) < STAND),
                "stand": stand,
            })
    return {"lines_cm": [[d, ii, round(line * 100)] for (d, ii), line in lines.items()],
            "crossings": out}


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
    crossings = crossings_from(csv_path)
    if csv_path.endswith(".tmp"):
        os.remove(csv_path)
    payload = json.dumps({"segments": segs}, separators=(",", ":"), sort_keys=True).encode()
    with open(SEGMENTS, "wb") as fh:
        fh.write(gzip.compress(payload, compresslevel=9, mtime=0))
    payload = json.dumps({"trips": trips}, separators=(",", ":"), sort_keys=True).encode()
    with open(TRIPS, "wb") as fh:
        fh.write(gzip.compress(payload, compresslevel=9, mtime=0))
    payload = json.dumps(crossings, separators=(",", ":"), sort_keys=True).encode()
    with open(CROSSINGS, "wb") as fh:
        fh.write(gzip.compress(payload, compresslevel=9, mtime=0))
    with open(SOURCE_JSON, "w", encoding="utf-8") as fh:
        json.dump({"doi": DOI, "url": URL, "source": source, "bytes": len(body), "rows": rows,
                   "sha256": hashlib.sha256(body).hexdigest(),
                   "note": "The portal's CSV output is not byte-stable across portal updates; "
                           "the row count is the stable check."}, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(f"{rows} rows, {len(segs)} segments -> {SEGMENTS}, {len(trips)} trips -> {TRIPS}, "
          f"{len(crossings['crossings'])} crossings -> {CROSSINGS}")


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
    return [{"x": [v / 100 for v in t["x_cm"]], "clear": [c == "1" for c in t["clear"]],
             "period": t["period"], "vehicle": t["vehicle"], "frame": t["frame"]} for t in trips]


def load_crossings():
    with gzip.open(CROSSINGS, "rb") as fh:
        return json.loads(fh.read())


def queues(crossings):
    """Queues discharged across each approach's line, lane by lane: a head that stood near the
    line, then each car behind it that was standing before the head moved off and moved off
    within FOLLOW_GO of the car ahead. Times in seconds."""
    lanes = {}
    for c in crossings:
        if c["lane"] in THROUGH_LANES:
            lanes.setdefault((c["period"], c["direction"], c["intersection"], c["lane"]), []).append(c)
    out = []
    for (period, d, ii, lane), cs in sorted(lanes.items()):
        cs.sort(key=lambda c: c["front_cs"])
        for i, c in enumerate(cs):
            st = c["stand"]
            if (st is None or st[3] != lane or c["halts"]
                    or not -2 <= st[2] / 100 <= HEAD_NEAR
                    or (st[1] - st[0]) / 100 < HEAD_STAND
                    or c["front_cs"] / 100 - st[1] / 100 > HEAD_GO):
                continue
            queue, head_go, prev_go = [c], st[1], st[1]
            for c2 in cs[i + 1:]:
                s2 = c2["stand"]
                if (s2 is None or s2[3] != lane or c2["halts"] or s2[0] > head_go - 50
                        or not prev_go <= s2[1] <= prev_go + FOLLOW_GO * 100):
                    break
                queue.append(c2)
                prev_go = s2[1]
            out.append({"approach": (d, ii), "lane": lane, "cars": queue,
                        "head_stand_m": st[2] / 100})
    return out


def through_cars(queue):
    """The leading run of through cars in a queue."""
    run = []
    for c in queue["cars"]:
        if c["class"] != 2 or c["movement"] != 1:
            break
        run.append(c)
    return run


def discharge(qs, rng):
    """Rear-crossing headways by queue position over through-car runs, and the saturation
    headway from SAT_FROM on with a bootstrap over queues."""
    by_position, saturation, check = {}, [], []
    for q in qs:
        run = through_cars(q)
        hs = [(run[n]["rear_cs"] - run[n - 1]["rear_cs"]) / 100 for n in range(1, len(run))]
        for n, h in enumerate(hs, start=2):
            by_position.setdefault(n, []).append(h)
        if hs[SAT_FROM - 2:]:
            saturation.append(hs[SAT_FROM - 2:])
        if hs[SAT_FROM - 1:]:
            check.append(hs[SAT_FROM - 1:])
    flat = [h for hs in saturation for h in hs]
    means = []
    for _ in range(BOOTSTRAP):
        sample = [h for hs in (rng.choice(saturation) for _ in saturation) for h in hs]
        means.append(sum(sample) / len(sample))
    return {"by_position": by_position, "queues": len(saturation), "headways": len(flat),
            "mean": sum(flat) / len(flat), "median": quantile(flat, 0.5),
            "ci95": (quantile(means, 0.025), quantile(means, 0.975)),
            "check_mean": sum(h for hs in check for h in hs) / sum(len(hs) for hs in check),
            "check_headways": sum(len(hs) for hs in check),
            "position_ci95": position_ci95(qs, rng), "line_speed": line_speed(qs, rng)}


def position_ci95(qs, rng):
    """For each position in POSITION_CI, a 95% bootstrap interval of its mean headway over the
    queues whose through-car run reaches it."""
    out = {}
    for n in POSITION_CI:
        hs = [(run[n - 1]["rear_cs"] - run[n - 2]["rear_cs"]) / 100
              for run in (through_cars(q) for q in qs) if len(run) >= n]
        means = sorted(sum(rng.choice(hs) for _ in hs) / len(hs) for _ in range(BOOTSTRAP))
        out[n] = (quantile(means, 0.025), quantile(means, 0.975))
    return out


def line_speed(qs, rng):
    """Median front-crossing speed of through cars from SAT_FROM on, m/s, with a 95% bootstrap
    interval over queues."""
    runs = [[c["speed_cms"] / 100 for c in run[SAT_FROM - 1:]]
            for run in (through_cars(q) for q in qs)]
    runs = [vs for vs in runs if vs]
    meds = [quantile([v for vs in (rng.choice(runs) for _ in runs) for v in vs], 0.5)
            for _ in range(BOOTSTRAP)]
    return {"speeds": sum(len(vs) for vs in runs), "p50": quantile([v for vs in runs for v in vs], 0.5),
            "ci95": (quantile(meds, 0.025), quantile(meds, 0.975))}


def start_wave(queue):
    """Least-squares slope of where each vehicle stood before the line on when it moved off,
    m/s, with the mean spacing between standing fronts and the mean delay between moving off."""
    xs = [c["stand"][2] / 100 for c in queue["cars"]]
    ts = [c["stand"][1] / 100 for c in queue["cars"]]
    mt, mx = sum(ts) / len(ts), sum(xs) / len(xs)
    stt = sum((t - mt) ** 2 for t in ts)
    if stt == 0:
        return None
    speed = sum((t - mt) * (x - mx) for t, x in zip(ts, xs)) / stt
    left = sum((x - mx - speed * (t - mt)) ** 2 for t, x in zip(ts, xs))
    return {"speed": speed, "spacing": (xs[-1] - xs[0]) / (len(xs) - 1),
            "delay": (ts[-1] - ts[0]) / (len(ts) - 1),
            "se": math.sqrt(left / (len(xs) - 2) / stt),
            "approach": queue["approach"],
            "through_cars": all(c["class"] == 2 and c["movement"] == 1 for c in queue["cars"]),
            "heavy": any(c["class"] != 2 for c in queue["cars"]),
            "turning": any(c["movement"] != 1 for c in queue["cars"])}


def between_queues(waves, rng):
    """Standard deviation of wave speed between queues once each fit's error is taken out,
    m/s, its 95% bootstrap interval, the observed one, and the between share of the variance."""
    def split(ws):
        speeds = [w["speed"] for w in ws]
        mean = sum(speeds) / len(speeds)
        observed = sum((v - mean) ** 2 for v in speeds) / (len(speeds) - 1)
        error = sum(w["se"] ** 2 for w in ws) / len(ws)
        return observed, max(0.0, observed - error)
    observed, between = split(waves)
    sds = [math.sqrt(split([rng.choice(waves) for _ in waves])[1]) for _ in range(BOOTSTRAP)]
    return {"queues": len(waves), "observed_sd": math.sqrt(observed), "between_sd": math.sqrt(between),
            "lo": quantile(sds, 0.025), "hi": quantile(sds, 0.975), "share": between / observed}


def eta_squared(waves):
    """Share of the variance of wave speed that lies between the approaches' means."""
    mean = sum(w["speed"] for w in waves) / len(waves)
    groups = {}
    for w in waves:
        groups.setdefault(w["approach"], []).append(w["speed"])
    between = sum(len(g) * (sum(g) / len(g) - mean) ** 2 for g in groups.values())
    return between / sum((w["speed"] - mean) ** 2 for w in waves)


def pearson(pairs):
    xs, ys = [p[0] for p in pairs], [p[1] for p in pairs]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sxy = sum((x - mx) * (y - my) for x, y in pairs)
    sxx, syy = sum((x - mx) ** 2 for x in xs), sum((y - my) ** 2 for y in ys)
    return sxy / math.sqrt(sxx * syy) if sxx and syy else 0.0


def correlation(pairs, rng):
    """Pearson r and its 95% bootstrap interval over the pairs."""
    rs = [pearson([rng.choice(pairs) for _ in pairs]) for _ in range(BOOTSTRAP)]
    return pearson(pairs), quantile(rs, 0.025), quantile(rs, 0.975)


def released_queue(p, length, hold=0.0, head_a=None):
    """A standing queue of RELEASED cars s0 apart behind a line at 0, released together with
    nothing ahead. Each car's time to reach STAND and its rear's time over the line, and the
    head's speed HEAD_AFTER seconds after its front crossed. With a hold, a standing car may
    not accelerate until hold seconds after the car ahead reached STAND: a start delay that
    leaves following a moving car unchanged. With head_a, the head alone takes that a."""
    v0, t, s0, a, b = p
    root = 2 * math.sqrt(a * b)
    x = [-k * (s0 + length) for k in range(RELEASED)]
    v = [0.0] * RELEASED
    go, cross = [None] * RELEASED, [None] * RELEASED
    front = [None] * RELEASED
    head_cross, head_after = None, []
    clock = 0.0
    while (cross[-1] is None or len(head_after) < len(HEAD_AFTER)) and clock < 300:
        acc = []
        for k in range(RELEASED):
            free = 1 - (v[k] / v0) ** DELTA
            if k == 0:
                acc.append((head_a or a) * free)
                continue
            if hold and go[k] is None and (go[k - 1] is None or clock < go[k - 1] + hold):
                acc.append(0.0)
                continue
            gap = x[k - 1] - x[k] - length
            want = s0 + max(0.0, v[k] * t + v[k] * (v[k] - v[k - 1]) / root)
            acc.append(a * (free - (want / gap) ** 2))
        clock += RELEASE_DT
        for k in range(RELEASED):
            nv = max(0.0, v[k] + acc[k] * RELEASE_DT)
            x[k] += (v[k] + nv) / 2 * RELEASE_DT
            v[k] = nv
            if go[k] is None and v[k] >= STAND:
                go[k] = clock
            if front[k] is None and x[k] > 0:
                front[k] = v[k]
            if cross[k] is None and x[k] - length >= 0:
                cross[k] = clock
        if head_cross is None and x[0] > 0:
            head_cross = clock
        if head_cross is not None and len(head_after) < len(HEAD_AFTER) \
                and clock >= head_cross + HEAD_AFTER[len(head_after)]:
            head_after.append(v[0])
    delays = [go[k] - go[k - 1] for k in range(1, RELEASED)]
    heads = [cross[k] - cross[k - 1] for k in range(1, RELEASED)]
    later = delays[1:]
    return {"wave": (s0 + length) / (sum(later) / len(later)), "delays": delays[:4],
            "headway": sum(heads[SAT_FROM - 2:]) / len(heads[SAT_FROM - 2:]),
            "headway_2": heads[0], "headways": heads[:5],
            "move_off_mean": sum(later) / len(later), "move_off_p50": quantile(later, 0.5),
            "line_speed_p50": quantile(front[SAT_FROM - 1:], 0.5), "head_after": head_after}


def past_line(qs, trips, crossing_data, cycle):
    """What lay past the line for each queue whose run of through cars reaches SAT_FROM, read
    from its head's trip: whether the road ahead was clear as its front crossed, and its speed
    HEAD_AFTER seconds later. Where the next line downstream is in view, the two lines'
    distance apart and the later one's onset after the earlier's, and of the heads, how many
    reached it without standing, stood first, or left view first; with the time they took and
    their speed over it."""
    by_trip = {(t["period"], t["vehicle"]): t for t in trips}
    by_crossing = {(c["period"], c["vehicle"], c["direction"], c["intersection"]): c
                   for c in crossing_data["crossings"]}
    along = {(d, ii): cm / 100 for d, ii, cm in crossing_data["lines_cm"]}
    after = {}
    for d in QUEUE_DIRECTIONS:
        order = sorted((x, ii) for (dd, ii), x in along.items() if dd == d)
        for (x1, i1), (x2, i2) in zip(order, order[1:]):
            after[(d, i1)] = (i2, x2 - x1)
    heads, speeds, lines = [], {s: [] for s in HEAD_AFTER}, {}
    for q in qs:
        run = through_cars(q)
        if len(run) < SAT_FROM:
            continue
        h = run[0]
        t = by_trip.get((h["period"], h["vehicle"]))
        if t is None:
            continue

        def at(cs):
            k = (cs / 10 - t["frame"]) / STEP
            i = int(k)
            if k < 0 or i + 1 >= len(t["x"]):
                return None
            return t["x"][i] + (t["x"][i + 1] - t["x"][i]) * (k - i), i
        x0, i0 = at(h["front_cs"])
        heads.append(t["clear"][i0])
        for s in HEAD_AFTER:
            lo, hi = at(h["front_cs"] + 100 * s - 50), at(h["front_cs"] + 100 * s + 50)
            if lo is not None and hi is not None:
                speeds[s].append(hi[0] - lo[0])
        line = lines.setdefault(q["approach"], {"heads": 0, "reached": [], "stood": 0, "left": 0})
        line["heads"] += 1
        if q["approach"] not in after:
            continue
        nxt, apart = after[q["approach"]]
        for k in range(i0 + 1, len(t["x"]) - 1):
            if t["x"][k] - x0 >= apart:
                c = by_crossing.get((h["period"], h["vehicle"], q["approach"][0], nxt))
                line["reached"].append(((k - i0) * STEP / 10, c and c["speed_cms"] / 100))
                break
            if (t["x"][k + 1] - t["x"][k - 1]) / (2 * STEP / 10) < STAND:
                line["stood"] += 1
                break
        else:
            line["left"] += 1
    for (d, ii), line in lines.items():
        if (d, ii) in after:
            nxt, apart = after[(d, ii)]
            line.update(next=nxt, apart=apart, onset_after=(cycle["lines"][(d, nxt)]["onset"]
                                                            - cycle["lines"][(d, ii)]["onset"]) % cycle["length"])
    return {"heads": len(heads), "clear": sum(heads), "speeds": speeds, "lines": lines}


def resultant(times, c):
    """Mean resultant length of times taken as phases of a cycle of c seconds, times its count."""
    return math.hypot(sum(math.cos(2 * math.pi * t / c) for t in times),
                      sum(math.sin(2 * math.pi * t / c) for t in times))


def circular_mean(times, c):
    """Mean phase of times in a cycle of c seconds, s."""
    angle = math.atan2(sum(math.sin(2 * math.pi * t / c) for t in times),
                       sum(math.cos(2 * math.pi * t / c) for t in times))
    return (angle / (2 * math.pi) * c) % c


def deviation(t, onset, c):
    """Time from onset to t, wrapped to within half a cycle, s."""
    return (t - onset + c / 2) % c - c / 2


def signal_cycle(qs):
    """One cycle length for all lines, the one at which the queue heads' move-off times line up
    best on the periods' shared clock, with each line's onset phase and band, and the same fit
    at other lengths and in each period alone. Heads are keyed by period and vehicle."""
    origin = min(q["cars"][0]["period"] for q in qs)
    heads = {}
    for q in qs:
        h = q["cars"][0]
        heads.setdefault(q["approach"], []).append(
            ((h["period"] - origin) / 1000 + h["stand"][1] / 100, (h["period"], h["vehicle"])))

    def strength(by_line, c):
        return sum(resultant([t for t, _ in v], c) for v in by_line.values()) / sum(map(len, by_line.values()))

    def fit(by_line):
        return max((strength(by_line, c), c) for c in CYCLE_GRID)
    best, length = fit(heads)
    periods = []
    for period in sorted({k[0] for v in heads.values() for _, k in v}):
        part = {line: [h for h in v if h[1][0] == period] for line, v in heads.items()}
        part = {line: v for line, v in part.items() if v}
        s, c = fit(part)
        periods.append((period, sum(map(len, part.values())), c, s))
    lines = {}
    for line, v in sorted(heads.items()):
        onset = circular_mean([t for t, _ in v], length)
        devs = [deviation(t, onset, length) for t, _ in v]
        lines[line] = {"onset": onset, "heads": len(v),
                       "band": (quantile(devs, ONSET_BAND[0]), quantile(devs, ONSET_BAND[1]))}
    return {"origin": origin, "length": length, "strength": best, "heads": heads, "lines": lines,
            "check": [(c, strength(heads, c)) for c in CYCLE_CHECK], "periods": periods}


def onset_reading(stop, cycle):
    """A free stop at a line going through, against its line's onset with its own move-off left
    out: its lane group, how long it stood, its move-off's deviation, and whether it lies in the
    line's band."""
    c = stop["crossing"]
    line = (c["direction"], c["intersection"])
    stood = (c["stand"][1] - c["stand"][0]) / 100
    if c["lane"] not in THROUGH_LANES or line not in cycle["lines"]:
        return {"group": "other_lane", "stood": stood, "deviation": None}
    key = (c["period"], c["vehicle"])
    onset = circular_mean([t for t, k in cycle["heads"][line] if k != key], cycle["length"])
    dev = deviation((c["period"] - cycle["origin"]) / 1000 + c["stand"][1] / 100, onset, cycle["length"])
    lo, hi = cycle["lines"][line]["band"]
    return {"group": "on_onset" if lo <= dev <= hi else "off_onset", "stood": stood, "deviation": dev}


def wave_onsets(waves, cycle):
    """Each start-wave queue's head against its line's onset, with its own move-off left out:
    wave speed's correlation with the deviation, its absolute value and how long the head
    stood, and the spread between the queues on the onset, with the median wave on and off."""
    rows = []
    for w in waves:
        h, line = w["head"], w["approach"]
        key = (h["period"], h["vehicle"])
        onset = circular_mean([t for t, k in cycle["heads"][line] if k != key], cycle["length"])
        dev = deviation((h["period"] - cycle["origin"]) / 1000 + h["stand"][1] / 100, onset, cycle["length"])
        lo, hi = cycle["lines"][line]["band"]
        rows.append((w, dev, lo <= dev <= hi, (h["stand"][1] - h["stand"][0]) / 100))
    rng = random.Random(SEED)
    on = [w for w, _, inside, _ in rows if inside]
    off = [w for w, _, inside, _ in rows if not inside]
    return {"queues": len(rows), "on": len(on),
            "vs_deviation": correlation([(w["speed"], d) for w, d, _, _ in rows], rng),
            "vs_abs_deviation": correlation([(w["speed"], abs(d)) for w, d, _, _ in rows], rng),
            "vs_stood": correlation([(w["speed"], s) for w, _, _, s in rows], rng),
            "spread_on": between_queues(on, rng),
            "on_p50": quantile([w["speed"] for w in on], 0.5),
            "off_p50": quantile([w["speed"] for w in off], 0.5),
            "deviation_p10_p90": (quantile([d for _, d, _, _ in rows], 0.1), quantile([d for _, d, _, _ in rows], 0.9)),
            "stood_p10_p90": (quantile([s for *_, s in rows], 0.1), quantile([s for *_, s in rows], 0.9))}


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
            found.append({"kind": "stop", "free": all(clear[lo:end + 1]), "x": x[lo:end + 1], "at": j,
                          "rest": x[j], "mean": v[b] * v[b] / (2 * dist), "peak": max(dec)})
        i = j + 1
    return found


def stop_places(trips, crossings):
    """Each free stop's place against the entry lines, keyed by the event's id: at a line
    (through or turning), before one, past the car's last line (by its movement there, with the
    distance past it), or elsewhere; and whether its trip ends within TRIP_END samples."""
    stands, passed = {}, {}
    for c in crossings:
        passed.setdefault((c["period"], c["vehicle"]), []).append(c)
        if c["stand"]:
            stands.setdefault((c["period"], c["vehicle"]), []).append(c)
    places = {}
    for t in trips:
        key = (t["period"], t["vehicle"])
        for ev in t["events"]:
            if ev["kind"] != "stop" or not ev["free"]:
                continue
            rest = t["frame"] + STEP * ev["at"]
            match = next((c for c in stands.get(key, []) if abs(c["stand"][0] / 10 - rest) <= PLACE_MATCH), None)
            past = None
            if match is not None:
                dist = match["stand"][2] / 100
                if -2 <= dist <= HEAD_NEAR:
                    place = "at_line_through" if match["movement"] == 1 else "at_line_turning"
                else:
                    place = "before_line"
            else:
                before = [c for c in passed.get(key, []) if c["front_cs"] / 10 <= rest]
                if before:
                    last = max(before, key=lambda c: c["front_cs"])
                    place = "past_line_" + {1: "through", 2: "left", 3: "right"}.get(last["movement"], "other")
                    k = min(len(t["x"]) - 1, max(0, round((last["front_cs"] / 10 - t["frame"]) / STEP)))
                    past = t["x"][ev["at"]] - t["x"][k]
                else:
                    place = "elsewhere"
            places[id(ev)] = {"place": place, "past": past, "crossing": match,
                              "trip_end": len(t["x"]) - 1 - ev["at"] <= TRIP_END}
    return places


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
    for t in trips:
        t["events"] = trip_events(t)
    events = [e for t in trips for e in t["events"]]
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
    places = stop_places(trips, load_crossings()["crossings"])
    at_line = [e for e in free_stops if places[id(e)]["place"] == "at_line_through"]
    not_at_line = [e for e in free_stops if places[id(e)]["place"] != "at_line_through"]
    place_profiles = {}
    for name, group in (("at_line_through", at_line), ("others", not_at_line)):
        rows = []
        for g in GRID_B:
            q, e = simplex(lambda q: pooled_rmse(lambda ev: red_stop(bounded(q[0], 0), bounded(q[1], 3), g,
                                                                     best[1], best[2], ev), group),
                           [20.0, 3.0], [3.0, 0.5], ITERATIONS_STOP)
            rows.append((g, e, bounded(q[0], 0), bounded(q[1], 3)))
        place_profiles[name] = (len(group), rows)

    reaction = []
    for mode, grid in (("delay", GRID_DELAY), ("anticipate", GRID_DELAY), ("ahead", GRID_AHEAD)):
        for g in grid:
            held = rmse_lagged(best, segs, g, mode)
            q, e = simplex(lambda q: rmse_lagged(q, segs, g, mode), list(best), STEPS, ITERATIONS_PROFILE)
            reaction.append((mode, g, held, e, clip(q)))
    by = {(row[0], row[1]): row for row in reaction}
    ahead_best = min((row for row in reaction if row[0] == "ahead"), key=lambda row: row[3])
    held_best = min(stop_held, key=lambda row: row[1])

    crossing_data = load_crossings()
    qs = queues(crossing_data["crossings"])
    flow = discharge(qs, random.Random(SEED))
    runs = [len(through_cars(q)) for q in qs]
    waves = []
    for q in qs:
        w = start_wave(q) if len(q["cars"]) >= WAVE_MIN else None
        if w is None:
            continue
        run = through_cars(q)
        hs = [(run[n]["rear_cs"] - run[n - 1]["rear_cs"]) / 100 for n in range(SAT_FROM - 1, len(run))]
        w["headway"] = sum(hs) / len(hs) if hs else None
        w["head"] = q["cars"][0]
        waves.append(w)
    wave_rng = random.Random(SEED)
    paired = [w for w in waves if w["headway"] is not None]
    wave_vs_headway = correlation([(w["speed"], w["headway"]) for w in paired], wave_rng)
    wave_vs_delay = correlation([(w["speed"], w["delay"]) for w in waves], wave_rng)
    spread_rng = random.Random(SEED)
    spread = between_queues(waves, spread_rng)
    spread_through = between_queues([w for w in waves if w["through_cars"]], spread_rng)
    approach_share = eta_squared(waves)
    queued_length = quantile([c["length_cm"] / 100 for q in qs for c in q["cars"] if c["class"] == 2], 0.5)
    released = [(name, p, released_queue(p, queued_length))
                for name, p in (("lankershim_pooled", best), ("table_i", TABLE_I), ("ring_refit", RING_REFIT))]
    held_queues = [(h, released_queue(best, queued_length, h)) for h in RELEASE_HOLDS]
    free_head_a = quantile(start_a, 0.5)
    free_head = released_queue(best, queued_length, head_a=free_head_a)
    cycle = signal_cycle(qs)
    beyond = past_line(qs, trips, crossing_data, cycle)
    onsets = {id(e): onset_reading(places[id(e)], cycle) for e in at_line}
    on_onset = [e for e in at_line if onsets[id(e)]["group"] == "on_onset"]
    met = wave_onsets(waves, cycle)
    on_onset_profile = []
    for g in GRID_B:
        q, e = simplex(lambda q: pooled_rmse(lambda ev: red_stop(bounded(q[0], 0), bounded(q[1], 3), g,
                                                                 best[1], best[2], ev), on_onset),
                       [20.0, 3.0], [3.0, 0.5], ITERATIONS_STOP)
        on_onset_profile.append((g, e, bounded(q[0], 0), bounded(q[1], 3)))
    on_onset_best = min(on_onset_profile, key=lambda row: row[1])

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
        "    Queue discharge: for northbound and southbound traffic, each intersection's line is",
        "    the median position of first entry into its int_id zone, kept with 100 entries and",
        "    30 m of tracked road behind it. A crossing is timed for the front and the rear (front",
        "    less length), from positions smoothed over ±0.5 s; standing is below 0.5 m/s over",
        "    ±0.5 s. In lanes 1–5, a queue's head stood at least 3 s within 10 m of the line in its",
        "    lane and crossed within 15 s of moving off; each car behind it in the lane follows it",
        "    while it stood there from before the head moved off and moved off within 5 s of the",
        "    car ahead. A car that stands within 10 s past the line is dropped and ends the queue.",
        "    Past the line: for each queue whose run of through cars reaches the fourth position,",
        "    its head's trip gives whether the road ahead was clear (no vehicle within 60 m) as its",
        "    front crossed, and its speed over ±0.5 s at 5, 10 and 15 s after. Where the next",
        "    line downstream is in view, the head reached it, stood first, or left view first; the",
        "    lines' distance apart is between their positions, and the next line's onset after",
        "    this one's is between their signal-cycle onsets, modulo the cycle.",
        "    Headways are between rear crossings, over each queue's leading run of through cars",
        "    (class 2, movement 1); the saturation headway is their mean from the fourth position",
        "    on, with a 95% bootstrap interval resampling queues (2,000, seed 20050616).",
        "    Start wave: in each queue of at least 4 vehicles, the least-squares slope of standing",
        "    distance before the line on the time of moving off. Its Pearson correlation with the",
        "    queue's mean headway from the fourth position on, and with its mean start delay, has a",
        "    95% bootstrap interval over queues. In the model, 15 cars of the queued cars'",
        "    median length stand s0 apart behind the line and are released together with nothing",
        "    ahead (0.01 s steps); the wave is the spacing over the mean start delay from the",
        "    third car on, and the headway is between rear crossings from the fourth car on.",
        "    The free-head queue gives its head alone the free-start fits' median a.",
        "    Spread: the variance of wave speed less the mean squared standard error of each",
        "    queue's slope, as a standard deviation between queues with a 95% bootstrap interval,",
        "    for all queues and for those of through cars only; eta squared over the approaches.",
        "    Free stops placed: a free stop is matched to the same car's crossing whose last stand",
        "    began within 1 s of its rest; at a line when that stand is -2 to 10 m before it,",
        "    through or turning by the movement, before a line when further; unmatched stops after",
        "    the car's last crossing are past that line, by its movement. The red-stop profile is",
        "    refitted over the stops at a line going through, and over the rest.",
        "    Signal cycle: one length for all six lines, the one in 90-110 s (steps of 0.05 s) at",
        "    which the queue heads' move-off times, on the two periods' shared clock, have the",
        "    greatest mean resultant length; each line's onset is its heads' circular mean phase,",
        "    and its band their 10th to 90th percentile deviation from it. A free stop at a line",
        "    going through, in lanes 1-5, is on the onset when its move-off, against its line's",
        "    onset with its own move-off left out, lies in the band; the red-stop profile is",
        "    refitted over those. Each start-wave queue's head is placed against its line's onset",
        "    the same way; wave speed's Pearson correlation with that deviation, its absolute value",
        "    and how long the head stood has a 95% bootstrap interval over queues, and the spread",
        "    between queues is taken over those on the onset.",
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
        f"    ngsim_arterial_free_stops_at_line_through: {len(at_line)}",
        f"    ngsim_arterial_red_stop_at_line_b_best: {min(place_profiles['at_line_through'][1], key=lambda row: row[1])[0]}",
        f"    ngsim_arterial_free_stops_on_green_onset: {len(on_onset)}",
        f"    ngsim_arterial_free_stops_off_green_onset: {sum(onsets[id(e)]['group'] == 'off_onset' for e in at_line)}",
        f"    ngsim_arterial_red_stop_on_onset_b_best: {on_onset_best[0]}",
        f"  - node: {NODES[4]}",
        f"    ngsim_arterial_delay_rmse_0_4_m: {r(by[('delay', 0.4)][3], 2)}",
        f"    ngsim_arterial_delay_rmse_0_8_m: {r(by[('delay', 0.8)][3], 2)}",
        f"    ngsim_arterial_delay_rmse_1_2_m: {r(by[('delay', 1.2)][3], 2)}",
        f"    ngsim_arterial_anticipate_rmse_0_8_m: {r(by[('anticipate', 0.8)][3], 2)}",
        f"    ngsim_arterial_delay_held_rmse_0_4_m: {r(by[('delay', 0.4)][2], 2)}",
        f"    ngsim_arterial_ahead_best_s: {ahead_best[1]}",
        f"    ngsim_arterial_ahead_best_rmse_m: {r(ahead_best[3], 2)}",
        f"    ngsim_arterial_ahead_best_t_s: {r(ahead_best[4][1], 2)}",
        f"  - node: {NODES[5]}",
        f"    ngsim_arterial_queues: {len(qs)}",
        f"    ngsim_arterial_queues_to_saturation: {flow['queues']}",
        f"    ngsim_arterial_headway_2_mean_s: {r(sum(flow['by_position'][2]) / len(flow['by_position'][2]), 2)}",
        f"    ngsim_arterial_headway_3_mean_s: {r(sum(flow['by_position'][3]) / len(flow['by_position'][3]), 2)}",
        f"    ngsim_arterial_saturation_headway_s: {r(flow['mean'], 2)}",
        f"    ngsim_arterial_saturation_flow_vphg: {round(3600 / flow['mean'])}",
        f"    ngsim_arterial_saturation_flow_ci95_low_vphg: {round(3600 / flow['ci95'][1])}",
        f"    ngsim_arterial_saturation_flow_ci95_high_vphg: {round(3600 / flow['ci95'][0])}",
        f"    ngsim_arterial_saturation_headway_median_s: {r(flow['median'], 2)}",
        f"    ngsim_arterial_saturation_headway_from_5_s: {r(flow['check_mean'], 2)}",
        f"  - node: {NODES[6]}",
        f"    ngsim_arterial_start_waves: {len(waves)}",
        f"    ngsim_arterial_start_wave_p50_kmh: {r(quantile([w['speed'] for w in waves], 0.5) * 3.6, 1)}",
        f"    ngsim_arterial_start_wave_p10_kmh: {r(quantile([w['speed'] for w in waves], 0.1) * 3.6, 1)}",
        f"    ngsim_arterial_start_wave_p90_kmh: {r(quantile([w['speed'] for w in waves], 0.9) * 3.6, 1)}",
        f"    ngsim_arterial_start_delay_p50_s: {r(quantile([w['delay'] for w in waves], 0.5), 2)}",
        f"    ngsim_arterial_standing_spacing_p50_m: {r(quantile([w['spacing'] for w in waves], 0.5), 2)}",
        f"    ngsim_arterial_wave_headway_r: {r(wave_vs_headway[0], 2)}",
        f"    ngsim_arterial_wave_delay_r: {r(wave_vs_delay[0], 2)}",
        f"    ngsim_arterial_idm_pooled_wave_kmh: {r(released[0][2]['wave'] * 3.6, 1)}",
        f"    ngsim_arterial_idm_pooled_saturation_headway_s: {r(released[0][2]['headway'], 2)}",
        f"    ngsim_arterial_wave_between_queue_sd_kmh: {r(spread['between_sd'] * 3.6, 1)}",
        f"    ngsim_arterial_wave_between_queue_share: {r(spread['share'], 2)}",
        f"    ngsim_arterial_wave_through_car_between_sd_kmh: {r(spread_through['between_sd'] * 3.6, 1)}",
        f"    ngsim_arterial_wave_approach_eta2: {r(approach_share, 3)}",
        f"    ngsim_arterial_wave_queues_on_onset: {met['on']}",
        f"    ngsim_arterial_wave_onset_deviation_r: {r(met['vs_deviation'][0], 2)}",
        f"    ngsim_arterial_wave_head_stood_r: {r(met['vs_stood'][0], 2)}",
        f"    ngsim_arterial_wave_on_onset_between_sd_kmh: {r(met['spread_on']['between_sd'] * 3.6, 1)}",
        f"  - node: {NODES[7]}",
        f"    ngsim_arterial_cycle_heads: {sum(v['heads'] for v in cycle['lines'].values())}",
        f"    ngsim_arterial_cycle_s: {r(cycle['length'], 2)}",
        f"    ngsim_arterial_cycle_strength: {r(cycle['strength'], 3)}",
        f"    ngsim_arterial_cycle_other_lengths_max_strength: {r(max(s_ for _, s_ in cycle['check'] if abs(_ - cycle['length']) > 5), 3)}",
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

    lines.append("  free_stop_places:")
    for name in ("at_line_through", "at_line_turning", "before_line", "past_line_through",
                 "past_line_left", "past_line_right", "past_line_other", "elsewhere"):
        group = [e for e in free_stops if places[id(e)]["place"] == name]
        if not group:
            continue
        lines.append(f"    - place: {name}")
        lines.append(f"      stops: {len(group)}")
        lines.append(f"      mean_dec_p50: {r(quantile([e['mean'] for e in group], 0.5), 2)}")
        lines.append(f"      trip_ends_within_1s: {sum(places[id(e)]['trip_end'] for e in group)}")
        past = [places[id(e)]["past"] for e in group if places[id(e)]["past"] is not None]
        if past:
            lines.append(f"      past_line_m_p50: {r(quantile(past, 0.5), 1)}")
    for name, (count, rows) in place_profiles.items():
        lines.append(f"  red_stop_profile_{name}:")
        lines.append(f"    stops: {count}")
        lines.append("    profile:")
        for g, e, v0, a in rows:
            lines.append(f"      - {{b: {g}, rmse_m: {r(e)}, v0: {r(v0)}, a: {r(a)}, sqrt_ab: {r(math.sqrt(a * g))}}}")

    lines.append("signal_cycle:")
    lines.append(f"  heads: {sum(v['heads'] for v in cycle['lines'].values())}")
    lines.append(f"  length_s: {r(cycle['length'], 2)}")
    lines.append(f"  strength: {r(cycle['strength'])}")
    lines.append("  other_lengths:")
    for c, s_ in cycle["check"]:
        lines.append(f"    - {{length_s: {c}, strength: {r(s_)}}}")
    lines.append("  periods:")
    for period, n, c, s_ in cycle["periods"]:
        lines.append(f"    - {{period: {period}, heads: {n}, length_s: {r(c, 2)}, strength: {r(s_)}}}")
    lines.append("  lines:")
    for (d, ii), v in cycle["lines"].items():
        lines.append(f"    - {{direction: {d}, intersection: {ii}, heads: {v['heads']}, onset_s: {r(v['onset'], 1)}, "
                     f"band_s: [{r(v['band'][0], 1)}, {r(v['band'][1], 1)}]}}")
    lines.append("  free_stops_at_line_through:")
    for name in ("on_onset", "off_onset", "other_lane"):
        group = [onsets[id(e)] for e in at_line if onsets[id(e)]["group"] == name]
        lines.append(f"    - group: {name}")
        lines.append(f"      stops: {len(group)}")
        if group:
            lines.append(f"      stood_s_p50: {r(quantile([g['stood'] for g in group], 0.5), 1)}")
            lines.append(f"      stood_s: [{', '.join(str(r(g['stood'], 1)) for g in sorted(group, key=lambda g: g['stood']))}]")
        if name == "off_onset":
            lines.append(f"      under_4s: {sum(g['stood'] < 4 for g in group)}")
    lines.append("  red_stop_profile_on_onset:")
    lines.append(f"    stops: {len(on_onset)}")
    lines.append("    profile:")
    for g, e, v0, a in on_onset_profile:
        lines.append(f"      - {{b: {g}, rmse_m: {r(e)}, v0: {r(v0)}, a: {r(a)}, sqrt_ab: {r(math.sqrt(a * g))}}}")

    lines.append("queue_discharge:")
    lines.append("  lines_m:")
    for d, ii, cm in crossing_data["lines_cm"]:
        lines.append(f"    - {{direction: {d}, intersection: {ii}, along_m: {r(cm / 100, 1)}}}")
    lines.append(f"  crossings: {len(crossing_data['crossings'])}")
    lines.append(f"  queues: {len(qs)}")
    lines.append("  by_approach:")
    for d, ii in sorted({q['approach'] for q in qs}):
        here = [n for q, n in zip(qs, runs) if q["approach"] == (d, ii)]
        lines.append(f"    - {{direction: {d}, intersection: {ii}, queues: {len(here)}, "
                     f"through_runs_of_4_or_more: {sum(n >= 4 for n in here)}}}")
    lines.append(f"  head_stand_m_p50: {r(quantile([q['head_stand_m'] for q in qs], 0.5), 2)}")
    lines.append("  by_position:")
    for n, hs in sorted(flow["by_position"].items()):
        lines.append(f"    - {{position: {n}, headways: {len(hs)}, mean_s: {r(sum(hs) / len(hs), 2)}, "
                     f"median_s: {r(quantile(hs, 0.5), 2)}, p10_s: {r(quantile(hs, 0.1), 2)}, "
                     f"p90_s: {r(quantile(hs, 0.9), 2)}"
                     + (f", mean_ci95_s: [{r(flow['position_ci95'][n][0], 2)}, {r(flow['position_ci95'][n][1], 2)}]"
                        if n in flow["position_ci95"] else "") + "}")
    lines.append(f"  saturation_from_position: {SAT_FROM}")
    lines.append(f"  saturation_queues: {flow['queues']}")
    lines.append(f"  saturation_headways: {flow['headways']}")
    lines.append(f"  saturation_headway_mean_s: {r(flow['mean'])}")
    lines.append(f"  saturation_headway_ci95_s: [{r(flow['ci95'][0])}, {r(flow['ci95'][1])}]")
    lines.append(f"  saturation_headway_median_s: {r(flow['median'])}")
    lines.append(f"  saturation_flow_vphg: {round(3600 / flow['mean'])}")
    lines.append(f"  saturation_from_5_headways: {flow['check_headways']}")
    lines.append(f"  saturation_from_5_mean_s: {r(flow['check_mean'])}")
    ls = flow["line_speed"]
    lines.append(f"  line_speed_from_{SAT_FROM}: {{speeds: {ls['speeds']}, p50_ms: {r(ls['p50'], 2)}, "
                 f"ci95_ms: [{r(ls['ci95'][0], 2)}, {r(ls['ci95'][1], 2)}]}}")
    lines.append("  past_line:")
    lines.append(f"    heads: {beyond['heads']}")
    lines.append(f"    clear_at_crossing: {beyond['clear']}")
    lines.append("    head_speed_after_crossing:")
    for s_, vs in beyond["speeds"].items():
        lines.append(f"      - {{after_s: {s_}, heads: {len(vs)}, p10_ms: {r(quantile(vs, 0.1), 1)}, "
                     f"p50_ms: {r(quantile(vs, 0.5), 1)}, p90_ms: {r(quantile(vs, 0.9), 1)}}}")
    lines.append("    by_line:")
    for (d, ii), v in sorted(beyond["lines"].items()):
        row = f"      - {{direction: {d}, intersection: {ii}, heads: {v['heads']}"
        if "next" in v:
            reached = v["reached"]
            row += (f", next_intersection: {v['next']}, apart_m: {r(v['apart'], 1)}, "
                    f"next_onset_after_s: {r(v['onset_after'], 1)}, reached: {len(reached)}, "
                    f"stood_first: {v['stood']}, left_view_first: {v['left']}")
            if reached:
                row += (f", time_p50_s: {r(quantile([x[0] for x in reached], 0.5), 1)}, "
                        f"speed_there_p50_ms: {r(quantile([x[1] for x in reached if x[1] is not None], 0.5), 1)}")
        else:
            row += ", next_intersection: null"
        lines.append(row + "}")

    lines.append("start_wave:")
    lines.append(f"  queues: {len(waves)}")
    for key, unit, scale in (("speed", "kmh", 3.6), ("spacing", "m", 1), ("delay", "s", 1)):
        for q in (0.1, 0.25, 0.5, 0.75, 0.9):
            lines.append(f"  {key}_p{round(q * 100)}_{unit}: {r(quantile([w[key] for w in waves], q) * scale, 2)}")
    for name, (rho, lo, hi), count in (("wave_vs_headway", wave_vs_headway, len(paired)),
                                       ("wave_vs_delay", wave_vs_delay, len(waves))):
        lines.append(f"  {name}: {{queues: {count}, r: {r(rho)}, ci95: [{r(lo)}, {r(hi)}]}}")
    lines.append("  spread:")
    for name, sp in (("all", spread), ("through_cars", spread_through)):
        lines.append(f"    {name}: {{queues: {sp['queues']}, observed_sd_kmh: {r(sp['observed_sd'] * 3.6, 2)}, "
                     f"between_sd_kmh: {r(sp['between_sd'] * 3.6, 2)}, ci95_kmh: [{r(sp['lo'] * 3.6, 2)}, "
                     f"{r(sp['hi'] * 3.6, 2)}], between_share: {r(sp['share'], 2)}}}")
    for name, key in (("with_heavy", "heavy"), ("with_turning", "turning")):
        group = [w["speed"] * 3.6 for w in waves if w[key]]
        lines.append(f"    {name}: {{queues: {len(group)}, p50_kmh: {r(quantile(group, 0.5), 1)}}}")
    lines.append(f"    approach_eta2: {r(approach_share, 3)}")
    lines.append("  against_onset:")
    lines.append(f"    queues: {met['queues']}")
    lines.append(f"    on_onset: {met['on']}")
    lines.append(f"    deviation_p10_p90_s: [{r(met['deviation_p10_p90'][0], 2)}, {r(met['deviation_p10_p90'][1], 2)}]")
    lines.append(f"    head_stood_p10_p90_s: [{r(met['stood_p10_p90'][0], 2)}, {r(met['stood_p10_p90'][1], 2)}]")
    for name in ("vs_deviation", "vs_abs_deviation", "vs_stood"):
        rho, lo, hi = met[name]
        lines.append(f"    {name}: {{r: {r(rho)}, ci95: [{r(lo)}, {r(hi)}]}}")
    sp = met["spread_on"]
    lines.append(f"    spread_on_onset: {{queues: {sp['queues']}, observed_sd_kmh: {r(sp['observed_sd'] * 3.6, 2)}, "
                 f"between_sd_kmh: {r(sp['between_sd'] * 3.6, 2)}, ci95_kmh: [{r(sp['lo'] * 3.6, 2)}, "
                 f"{r(sp['hi'] * 3.6, 2)}], between_share: {r(sp['share'], 2)}}}")
    lines.append(f"    on_onset_p50_kmh: {r(met['on_p50'] * 3.6, 1)}")
    lines.append(f"    off_onset_p50_kmh: {r(met['off_p50'] * 3.6, 1)}")
    lines.append(f"  model_car_length_m: {r(queued_length, 2)}")
    lines.append("  released_queue:")
    for name, p, out_ in released:
        lines.append(f"    - set: {name}")
        lines.append(f"      parameters: [{', '.join(str(r(v)) for v in p)}]")
        lines.append(f"      wave_kmh: {r(out_['wave'] * 3.6, 1)}")
        lines.append(f"      start_delays_s: [{', '.join(str(r(d, 2)) for d in out_['delays'])}]")
        lines.append(f"      headway_2_s: {r(out_['headway_2'], 2)}")
        lines.append(f"      saturation_headway_s: {r(out_['headway'], 3)}")
        lines.append(f"      saturation_flow_vphg: {round(3600 / out_['headway'])}")
        lines.append(f"      headways_2_6_s: [{', '.join(str(r(h, 2)) for h in out_['headways'])}]")
        lines.append(f"      move_off_mean_s: {r(out_['move_off_mean'], 3)}")
        lines.append(f"      move_off_p50_s: {r(out_['move_off_p50'], 3)}")
        lines.append(f"      line_speed_p50_ms: {r(out_['line_speed_p50'], 2)}")
        lines.append(f"      head_speed_after_crossing_ms: [{', '.join(str(r(v, 1)) for v in out_['head_after'])}]")
    lines.append("  released_queue_free_head:")
    lines.append("    set: lankershim_pooled")
    lines.append(f"    head_a: {r(free_head_a, 2)}")
    lines.append(f"    wave_kmh: {r(free_head['wave'] * 3.6, 1)}")
    lines.append(f"    move_off_mean_s: {r(free_head['move_off_mean'], 3)}")
    lines.append(f"    headways_2_6_s: [{', '.join(str(r(x, 2)) for x in free_head['headways'])}]")
    lines.append(f"    saturation_headway_s: {r(free_head['headway'], 3)}")
    lines.append(f"    line_speed_p50_ms: {r(free_head['line_speed_p50'], 2)}")
    lines.append(f"    head_speed_after_crossing_ms: [{', '.join(str(r(v, 1)) for v in free_head['head_after'])}]")
    lines.append("  released_queue_held:")
    for h, out_ in held_queues:
        lines.append(f"    - set: lankershim_pooled")
        lines.append(f"      hold_s: {h}")
        lines.append(f"      wave_kmh: {r(out_['wave'] * 3.6, 1)}")
        lines.append(f"      move_off_mean_s: {r(out_['move_off_mean'], 3)}")
        lines.append(f"      move_off_p50_s: {r(out_['move_off_p50'], 3)}")
        lines.append(f"      headways_2_6_s: [{', '.join(str(r(x, 2)) for x in out_['headways'])}]")
        lines.append(f"      saturation_headway_s: {r(out_['headway'], 3)}")
        lines.append(f"      line_speed_p50_ms: {r(out_['line_speed_p50'], 2)}")

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "ngsim-arterial.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
