---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, pedestrian casualties in collisions at a private drive or entrance"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, in collisions coded 'Using private drive or entrance'; the collision, vehicle and casualty files joined to count them by where the pedestrian was, the striking vehicle's manoeuvre and junction location, age and fatality, against all other pedestrian casualties."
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

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
for the last 5 years; the same release as
[pedestrian casualties by vehicle manoeuvre](dft-stats19-2021-2025-reversing-pedestrians.md),
whose scope statement ("personal injury collisions on public roads that are reported to the
police") applies here too.

## What was read

Every collision row's `junction_detail`; every vehicle row's `vehicle_manoeuvre`,
`junction_location` and `vehicle_type`; every pedestrian casualty row's `pedestrian_location`,
`casualty_severity` and `age_band_of_casualty`. Pedestrians are casualty class 3. Each
pedestrian was joined to the vehicle with the same `collision_index` and `vehicle_reference`,
and to the collision by `collision_index`. All 94,398 matched. Counts are this catalog's own
tally.

Code labels, from the data guide, sheet `2024_code_list`:
- `junction_detail` 18 "Using private drive or entrance". The sheet
  `2011_to_2024_conversion` maps `junction_detail_historic` 8 "Private drive or entrance" to
  it, one to one.
- `junction_location` (vehicle) 5 "Leaving main road"; 6 "Entering main road".
- `vehicle_manoeuvre` 1 "Reversing"; 5 "Moving off"; 9 "Turning right"; 19 "Going ahead".
- `pedestrian_location` 6 "On footway or verge".
- `age_band_of_casualty` 1 "0 - 5"; 11 "Over 75"; -1 missing.
- `vehicle_type` 9 "Car"; 19 "Van / Goods 3.5 tonnes mgw or under".

## Pedestrian casualties at a private drive or entrance

| | At a private drive (18) | All other pedestrian casualties |
|---|---:|---:|
| Pedestrian casualties | 1,879 | 92,519 |
| On footway or verge (6) | 628 | 11,607 |
| Struck by a reversing vehicle (1) | 378 | 5,219 |
| Aged over 75 (band 11) | 239 | 6,072 |
| Aged 0–5 (band 1) | 98 | 3,507 |
| Age missing | 33 | 2,195 |
| Fatal | 35 | 1,889 |
| Fatal, aged over 75 | 11 | 441 |
| Struck by a car (9) | 1,496 | 67,979 |
| Struck by a van of 3.5 t or under (19) | 193 | 6,916 |

By year at a private drive: 301 in 2021, 366 in 2022, 396 in 2023, 428 in 2024, 388 in 2025.

**The striking vehicle's position, at a private drive.** "Entering main road" 659; "Leaving
main road" 312; "Approaching junction or waiting/parked at junction approach" 405; "Mid
Junction - on roundabout or on main road" 213; other or missing 290.

Of the 659 pedestrians struck by a vehicle entering the main road, the manoeuvre was
reversing for 182, moving off for 134, turning right for 134, turning left for 88 and going
ahead for 67. Of the 312 struck by a vehicle leaving the main road, it was turning right for
132, turning left for 68 and reversing for 55.

Of the 628 struck on the footway or verge at a private drive, 279 were struck by a vehicle
entering the main road and 125 by one leaving it. 193 were struck by a reversing vehicle; 108
of those were by a vehicle reversing out towards the main road.

## Defects noticed

- **The code is for the collision, not the vehicle.** `junction_detail` describes the site.
  A pedestrian struck by a vehicle "Going ahead" on the main road past a drive (417 of the
  1,879) is counted the same as one struck by the car using the drive.
- **No exposure.** Nothing counts drives, vehicle movements across them or people walking
  past. These are shares of casualties, not risks.
- **Public roads only.** A collision wholly within a private drive or a car park is outside
  the data, so a child struck on the family drive is not here.
- **Severity recording changed.** Only fatal and total counts are used, as in the companion
  entry.
- **The 2024 and 2025 rows are mostly native.** For 2021–2023 every row came from the
  historic code; in 2024 and 2025, 2,610 of the 4,400 collisions at a drive have no historic
  code. That the native and converted codes mean the same is the guide's mapping, not checked
  here.
