---
name: "NGSIM vehicle trajectories — Lankershim Boulevard, Los Angeles, 16 June 2005"
description: "Every vehicle's position at 10 Hz for 30 minutes of the morning peak on about 500 m of a signalized arterial with three signalized intersections, read by the ngsim-arterial connector; leader–follower car segments kept as a compact fixture and the IDM fitted to them."
type: dataset
obtained: true
retrieved: 2026-10-18
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.21949/1504477
    description: dataset DOI, resolving to the data.transportation.gov record 8ect-6jqj
  - kind: url
    value: "https://data.transportation.gov/resource/8ect-6jqj.csv?$where=location='lankershim'"
    description: "the Lankershim rows through the SODA API, 1,607,319 rows, 217,489,773 bytes as 21 columns (sha256 059ae763…), read at fetch and reduced to car-following segments"
  - kind: url
    value: https://data.transportation.gov/d/8ect-6jqj
    description: dataset record, with the licence (CC BY-SA 3.0 Unported), column descriptions and the Lankershim metadata PDF (sha256 1d4673ba…)
---

U.S. Department of Transportation Federal Highway Administration, *Next Generation Simulation
(NGSIM) Vehicle Trajectories and Supporting Data*, 2016, provided by ITS DataHub through
data.transportation.gov. The Lankershim Boulevard set. Licensed CC BY-SA 3.0 Unported.

## What was read

- **The site, from the metadata.** "The study area, which consisted of bidirectional data of the
  three to four lane arterial segments and complete coverage of three signalized intersections,
  was approximately 500 meters (1,600 feet) in length." Data are "segmented into two 15-minute
  periods (8:30 a.m. to 8:45 a.m. and 8:45 a.m. to 9:00 a.m.). These periods represent primarily
  congested conditions on the arterial." Five cameras on a 36-story building recorded it on
  16 June 2005, and positions are given "every one-tenth of a second".
- **Columns.** Per vehicle and frame: local x and y in feet, speed in feet per second, vehicle
  class and length, lane, direction, intersection and section ids, and the id of the vehicle
  ahead in the same lane, `preceding`, with `space_headway` front to front.
- **Codes, from the record's column descriptions.** `local_y` is the "front center of the
  vehicle". `int_id` names the intersection a vehicle is "in the immediate vicinity of",
  numbered 1 to 4 "with intersection 1 at the southernmost", and is 0 on a section between
  them. `direction` is "1 - east-bound (EB), 2 - north-bound (NB), 3 - west-bound (WB), 4 -
  south-bound (SB)", and `movement` is "1 - through (TH), 2 - left-turn (LT), 3 - right-turn
  (RT)". `v_class` is "1 - motorcycle, 2 - auto, 3 - truck".
- **Kept.** At fetch, pairs where a car (class 2) follows a vehicle other than a motorcycle in
  the same lane and direction, the headway agrees with the positions within 1 m, and the gap
  stays under 60 m for at least 15 s with the follower reaching 5 m/s. Positions are smoothed
  over ±0.5 s and kept every 0.5 s. That gives 2,015 segments, 86,050 s, in
  `fixtures/ngsim-arterial/lankershim-2005/segments.json.gz`, under CC BY-SA 3.0 with a NOTICE.
- **Speeds.** In those segments the follower's median speed is 4.2 km/h and its 95th percentile
  52.3 km/h. It stands still 47% of the time.
- Computed by the ngsim-arterial connector, `.yidam/computed/ngsim-arterial.yml`.

## Defects noticed

- **The lane codes are described for another site.** The `lane_id` description, "Lane 1 is
  farthest left lane; lane 5 is farthest right lane", goes on to the auxiliary lane and ramps
  of US-101. The Lankershim rows also carry lanes 11, 12, 31 and 101, which it does not
  describe.
- **Stop lines are not given.** The data hold no signal phases and no stop-line positions; the
  start of an intersection's `int_id` zone is the nearest marked line.

- **The two periods share one clock.** Their `global_time` values overlap and vehicle ids repeat
  between them. The period is recovered as `global_time − 100·frame_id`, which takes exactly two
  values.
- **Speeds and accelerations are noisy.** `v_vel` is a finite difference of position and carries
  its noise, about 0.45 m/s RMS. `v_acc` is clipped and quantised. Neither is used; speeds are
  recomputed from smoothed positions.
- **No speed limit is stated** in the metadata.
- **The metadata's clock is local time.** The periods decode to 15:28 and 15:45 UTC, that is
  08:28 and 08:45 Pacific daylight time, a couple of minutes before the stated 8:30.
