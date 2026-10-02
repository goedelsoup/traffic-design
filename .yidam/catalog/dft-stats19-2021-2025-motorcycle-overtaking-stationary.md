---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, two-vehicle collisions with a motorcycle overtaking stationary vehicles"
description: "Police-recorded two-vehicle injury collisions in Great Britain, 2021–2025, where a motorcycle was coded as overtaking a stationary vehicle on its offside or overtaking on the nearside, against those where it was going ahead; the other vehicle's type, manoeuvre, junction location and point of impact, collision severity, speed limit and area; with pedal cycles overtaking stationary vehicles for contrast."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-last-5-years.csv
    description: vehicle file, last 5 years, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: collision file, last 5 years, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-last-5-years.csv
    description: casualty file, last 5 years, as read
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
for the last 5 years; the same release as
[U-turn collisions](dft-stats19-2021-2025-u-turn-collisions.md).

**What was read:** every vehicle row's `vehicle_type`, `vehicle_manoeuvre`,
`junction_location` and `first_point_of_impact`; the `collision_severity`, `speed_limit`,
`urban_or_rural_area` and `junction_detail` of the selected collisions; and the
`casualty_class` and `casualty_severity` of riders, matched by vehicle reference. Counts are
by this catalog's own tally.

Code labels, from the data guide, sheet 1:
- `vehicle_manoeuvre` 14 "Overtaking stationary vehicle on its offside"; 15 "Overtaking on
  nearside (passengers side nearest kerb)"; 19 "Going ahead"; 9 "Turning right"; 10 "Waiting
  to turn right"; 6 "U-turn"; 5 "Moving off"; 7 "Turning left"; 2 "Parked". The guide marks
  this field "New field added with the 2024 data - data collected in or converted to the 2024
  STATS19 specification".
- Motorcycles are `vehicle_type` 2, 3, 4, 5, 23 and 97; 1 "Pedal cycle"; 9 "Car".
- `junction_location` 0 "Not at or within 20 metres of junction"; 1 "Approaching junction or
  waiting/parked at junction approach"; 5 "Leaving main road"; 6 "Entering main road"; 8 "Mid
  Junction - on roundabout or on main road".
- `first_point_of_impact` 1 "Front"; 3 "Offside"; 4 "Nearside".

The set: collisions with exactly two vehicle rows, one a motorcycle (or pedal cycle) coded
with the manoeuvre. Collision-level figures count each collision once; the other vehicle's
figures count each motorcycle row.

## Motorcycle overtaking a stationary vehicle on its offside (14)

1,936 motorcycle rows in 1,933 collisions: 418, 411, 375, 373 and 359 for 2021 to 2025.

| | Overtaking stationary (14) | Going ahead (19) |
|---|---:|---:|
| Collisions | 1,933 | 33,764 |
| Killed or serious | 581 (30.1%) | 13,089 (38.8%) |
| Fatal | 10 (0.52%) | 733 (2.17%) |
| 30 mph only: killed or serious | 340 of 1,158 (29.4%) | 6,537 of 18,388 (35.6%) |
| Urban | 1,556 (80.5%) | 23,652 (70.1%) |
| 20 mph limit | 411 (21.3%) | 5,818 (17.2%) |
| Motorcycle rows | 1,936 | 34,144 |
| Other vehicle turning right (9) | 871 (45.0%) | 11,050 (32.4%) |
| Other vehicle making a U-turn (6) | 230 (11.9%) | 1,410 |
| Other vehicle waiting to turn right (10) | 140 (7.2%) | 954 |
| Other vehicle moving off (5) | 203 (10.5%) | 2,765 |
| Other vehicle a car (9) | 1,570 (81.1%) | 27,414 |
| Other vehicle's first impact offside (3) | 917 (47.4%) | 7,979 |
| Motorcycle's first impact front (1) | 1,228 (63.4%) | 22,447 |
| Rider killed or seriously injured, of riders matched | 550 of 1,835 (30.0%) | 12,563 of 32,362 (38.8%) |

Where the other vehicle was turning right: killed or serious in 287 of 871 collisions (33.0%)
against 4,682 of 11,050 (42.4%) for a motorcycle going ahead; at 30 mph, 185 of 568 (32.6%)
against 2,723 of 6,828 (39.9%).

Where the turning-right vehicle was, for code 14: entering main road 253, approaching the
junction 191, leaving main road 154, mid junction 134, not at a junction 93. U-turns were
mostly not at a junction (164 of 230).

Junction detail of the 14 set: T or staggered 871, not at a junction 629, other junction 167,
private drive or entrance 133, crossroads 104.

## Motorcycle overtaking on the nearside (15)

1,435 collisions. Other vehicle turning right 460 (32.1%), turning left 260 (18.1%), going
ahead 194. Other vehicle's first impact nearside 555 (38.7%). Killed or serious 489 (34.1%).

## Pedal cycle overtaking a stationary vehicle on its offside (14)

915 collisions. Other vehicle parked (2) 292 (31.9%), turning right 114 (12.5%). Other
vehicle's first impact offside 473 (51.7%). Killed or serious 252 (27.5%).

## Defects

- **No exposure.** Nothing counts how often motorcyclists overtake stationary traffic, so
  these are shares of collisions, not risks. [verified]
- **"Overtaking stationary" is not "filtering".** The code covers passing a queue and passing
  one stopped or parked vehicle alike, and says nothing of the speed of either. [verified]
- **Two-vehicle collisions only.** [verified]
- **Manoeuvre is the officer's coding**, which the 2024 specification converted for earlier
  years. [verified]
- **Riders matched by vehicle reference** and casualty class 1; 101 of the 1,936 code-14
  motorcycles had no matched rider casualty. [verified]
