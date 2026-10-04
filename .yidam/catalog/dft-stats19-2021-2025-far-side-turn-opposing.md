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
`speed_limit` and `collision_year`; in a later reading, `age_band_of_driver` and
`light_conditions`. Counts are by this catalog's own tally.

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

## Driver age, turner against going-ahead

A later reading compared the age band of the turning driver with that of the going-ahead
driver, counting only vehicles of `vehicle_type` 8, 9 or 19 (taxi or private hire, car, van
or goods vehicle of 3.5 tonnes or under) on each side. `age_band_of_driver` 4 "16 - 20", 5
"21 - 25", 6 "26 - 35", 7 "36 - 45", 8 "46 - 55", 9 "56 - 65", 10 "66 - 75", 11 "Over 75".
Of 18,912 such driver rows in the opposing set, 1,141 (6.0%) had no age.

| Age band | Turning right | Going ahead | Ratio |
|---|---:|---:|---:|
| 16–20 | 981 | 383 | 2.56 |
| 21–25 | 1,302 | 697 | 1.87 |
| 26–35 | 2,489 | 1,505 | 1.65 |
| 36–45 | 2,201 | 1,244 | 1.77 |
| 46–55 | 1,803 | 979 | 1.84 |
| 56–65 | 1,329 | 758 | 1.75 |
| 66–75 | 775 | 406 | 1.91 |
| Over 75 | 723 | 195 | 3.71 |

The reader's odds ratios against 26–55, crude, then Mantel–Haenszel over junction control (2
or 4) × speed limit (30 mph or less, 40 mph or more), Robins–Breslow–Greenland 95% intervals:

| Band | Crude | Stratified | Signals | Give way |
|---|---|---|---|---|
| 16–20 | 1.47 (1.30–1.67) | 1.62 (1.43–1.84) | 2.38 (1.97–2.88) | 1.07 (0.90–1.27) |
| 21–25 | 1.07 (0.97–1.19) | 1.09 (0.98–1.20) | 1.42 (1.22–1.66) | 0.89 (0.77–1.01) |
| 56–65 | 1.01 (0.91–1.11) | 1.00 (0.90–1.11) | 0.87 (0.74–1.03) | 1.03 (0.91–1.17) |
| 66–75 | 1.10 (0.97–1.24) | 1.11 (0.97–1.26) | 1.07 (0.85–1.34) | 1.02 (0.87–1.20) |
| Over 75 | 2.13 (1.81–2.51) | 2.10 (1.77–2.48) | 1.55 (1.16–2.07) | 2.20 (1.79–2.70) |

In the 5,876 collisions where both vehicles were of these types, over 75 against 26–55 was
2.26 (1.87–2.74) and 66–75 was 1.02 (0.87–1.19). By light, over 75: daylight (`light_conditions`
1) 1.99 (1.67–2.37), darkness (4–7) 2.98 (1.87–4.73), ratio of the two 1.50 (0.91–2.46);
66–75: daylight 1.00 (0.87–1.16), darkness 1.46 (1.11–1.92), ratio 1.45 (1.06–1.98).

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
- **Going-ahead drivers as exposure is the reader's assumption.** The age comparison treats
  the going-ahead driver as a sample of the drivers passing those junctions, the
  quasi-induced exposure method. The turner is not always at fault, and older drivers may
  drive at different times and places from those who meet them; the data give neither.
- **Driving side.** In Great Britain the turn across the opposing lanes is a right turn.
