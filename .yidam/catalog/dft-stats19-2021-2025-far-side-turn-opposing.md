---
name: "Department for Transport — road safety open data (STATS19), collision and vehicle files 2021–2025, two-vehicle junction collisions between a vehicle turning right and an opposing vehicle going ahead"
description: "Police-recorded personal injury collisions at junctions in Great Britain, 2021–2025, between exactly two vehicles: one turning right, the other going ahead from the opposite direction; severity, junction control, junction type, speed limit and each vehicle's type, against all two-vehicle junction collisions."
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
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision and vehicle files for the
last 5 years; the same release as
[two-vehicle U-turn collisions](dft-stats19-2021-2025-u-turn-collisions.md), which counts
every two-vehicle collision with a right-turning vehicle. This entry narrows that to
junctions and to an opposing vehicle going straight on.

**What was read:** every vehicle row's `vehicle_manoeuvre`, `vehicle_type`,
`vehicle_direction_from` and `vehicle_direction_to`; every collision row's
`number_of_vehicles`, `collision_severity`, `junction_detail`, `junction_control`,
`speed_limit` and `collision_year`. Counts are by this catalog's own tally.

Code labels, from the data guide, sheet 1: `vehicle_manoeuvre` 9 "Turning right", 19 "Going
ahead". `vehicle_direction_from` and `vehicle_direction_to` 1 to 8 run "North", "North East",
"East", "South East", "South", "South West", "West", "North West". `junction_detail` 0 "Not
at junction or within 20 metres", 13 "T or staggered junction", 16 "Crossroads", 17
"Junction with more than four arms (not roundabout)", 18 "Using private drive or entrance",
19 "Other junction". `junction_control` 2 "Auto traffic signal", 4 "Give way or
uncontrolled". `collision_severity` 1 "Fatal", 2 "Serious", 3 "Slight". Motorcycles are
`vehicle_type` 2, 3, 4, 5, 23 and 97; 1 "Pedal cycle"; 8 "Taxi/Private hire car"; 9 "Car".

**The set.** Collisions with `number_of_vehicles` 2 and exactly two vehicle rows, at a
junction (`junction_detail` 13, 16, 17 or 19; private drives, not-at-junction, missing and
unknown left out): 156,899. Of these, 38,868 had one vehicle turning right and the other
going ahead, from any directions. The opposing subset requires the two vehicles'
`vehicle_direction_from` to be opposite compass points, and the going-ahead vehicle's
`vehicle_direction_to` to be opposite its own `from`: 13,297 collisions.

| 2021–2025, two vehicles, at a junction | Opposing turn-right / going-ahead | All |
|---|---:|---:|
| Collisions | 13,297 | 156,899 |
| Fatal / serious / slight | 124 / 3,711 / 9,462 | 984 / 31,405 / 124,510 |
| Auto traffic signal | 4,382 | 33,174 |
| Give way or uncontrolled | 8,700 | 116,695 |
| Including a motorcycle | | 34,733 |
| Including a pedal cycle and no motorcycle | | 39,659 |

By year, 2021 to 2025, the opposing set held 2,708, 2,931, 2,679, 2,419 and 2,560
collisions.

Within the opposing set, by the type of the vehicle going ahead:

| Going-ahead vehicle | Collisions | Fatal | Serious | Slight |
|---|---:|---:|---:|---:|
| Motorcycle | 3,184 | 82 | 1,398 | 1,704 |
| Pedal cycle | 3,344 | 13 | 988 | 2,343 |
| Car or taxi / private hire car | 6,040 | 27 | 1,142 | 4,871 |
| Any other | 729 | 2 | 183 | 544 |

The turning vehicle was a car in 11,414 of the 13,297, and a van or goods vehicle of 3.5
tonnes or under in 869.

Within the opposing set, by junction control, junction type and speed limit:

| | Collisions | Fatal | Serious | Slight |
|---|---:|---:|---:|---:|
| Auto traffic signal | 4,382 | 23 | 989 | 3,370 |
| Give way or uncontrolled | 8,700 | 100 | 2,664 | 5,936 |
| T or staggered junction | 7,882 | 90 | 2,358 | 5,434 |
| Crossroads | 3,556 | 20 | 864 | 2,672 |
| 20 mph | 2,071 | 5 | 561 | 1,505 |
| 30 mph | 8,330 | 53 | 2,210 | 6,067 |
| 40 mph | 1,370 | 19 | 406 | 945 |
| 60 mph | 1,006 | 34 | 368 | 604 |

## Defects noticed

- **No exposure.** No count of turns made or of opposing traffic, so these compare crash
  mixes, not risks.
- **Directions are police-coded compass points.** At a skewed junction "opposite" points may
  not match the road's geometry, and the turning vehicle's `vehicle_direction_to` is not
  checked. Some opposing conflicts fall outside the set and some others may fall in.
- **Two-vehicle set only.** Three-vehicle collisions, for example a turner struck after a
  waiting vehicle masked the oncoming one, are left out.
- **Collision severity is the worst casualty's.** It does not say which road user was hurt.
  Casualty rows were not read.
- **Severity coding changed across forces.** Forces using injury-based reporting record more
  injuries as serious. The collision file carries adjusted severity fields, which were not
  used here.
- **Signal phasing is not recorded.** Whether the right turn ran on a permissive or a
  protected phase at signals cannot be told from the data.
- **Driving side.** In Great Britain the turn across the opposing lanes is a right turn.
