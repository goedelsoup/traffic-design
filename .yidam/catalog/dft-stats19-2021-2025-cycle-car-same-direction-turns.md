---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, a pedal cycle and a car turning the same way from the same approach"
description: "Police-recorded injury collisions in Great Britain, 2021–2025, between exactly one pedal cycle and one car or taxi that were both turning right, or both turning left, and came from the same direction: which vehicle's front struck which, at signals and overall, with severity."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: collision file, last 5 years, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-last-5-years.csv
    description: vehicle file, last 5 years, as read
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

Department for Transport, *Road safety open data*, the collision and vehicle files for the
last 5 years; the same release as
[ridden horses](dft-stats19-2021-2025-ridden-horses.md), whose scope statement applies here
too.

## What was read

Every collision with exactly two vehicle rows, one `vehicle_type` 1 "Pedal cycle" and one 9
"Car" or 8 "Taxi/Private hire car". The manoeuvre is `vehicle_manoeuvre_historic`, falling back
to `vehicle_manoeuvre` where missing; both vehicles had to be 9 "Turning right" or 10 "Waiting
to turn right", or both 7 "Turning left" or 8 "Waiting to turn left". Both had to share
`vehicle_direction_from`, excluding 0 "Parked", 9 "unknown (self reported)" and −1. Also read:
`first_point_of_impact` (1 Front, 2 Back, 3 Offside, 4 Nearside), `junction_control` 2 "Auto
traffic signal", and `collision_severity`. Counts are this catalog's own tally.

A collision is "car front into cycle" when the car's first impact was its front and the
cycle's was back or a side; "cycle front into car" the reverse; "side to side" when both were
sides; other, none or unknown otherwise.

## Counts

| | Both turning right | Both turning left |
|---|---:|---:|
| Collisions | 250 | 196 |
| Serious (none fatal) | 58 (23.2%) | 38 (19.4%) |
| Car front into cycle | 121 (48.4%) | 58 (29.6%) |
| Side to side | 52 (20.8%) | 63 (32.1%) |
| Front to front | 30 (12.0%) | 17 (8.7%) |
| Cycle front into car | 17 (6.8%) | 32 (16.3%) |
| Other, none or unknown | 30 (12.0%) | 26 (13.3%) |

- **Where the car's front struck the cycle.** Turning right: the cycle's back 90, offside 20,
  nearside 11. Turning left: back 37, offside 13, nearside 8.
- **At signals.** Turning right, 50 collisions: car front into cycle 28, side to side 13, front
  to front 3, cycle front into car 3, other 3. Turning left, 48: side to side 18, car front
  into cycle 14, cycle front into car 8, other 5, front to front 3.

## Defects noticed

- **Waiting codes included.** "Waiting to turn" is counted as turning, so some collisions may
  have one vehicle stationary.
- **Impact points are the officer's record.** They say which part struck first, not which
  driver or rider was at fault, nor the speeds.
- **No lane or path.** Whether the cycle used a cycle lane, a two-stage turn box or the
  traffic lane is not read here.
- **Left-hand traffic.** Britain's turn across oncoming traffic is the right turn.
