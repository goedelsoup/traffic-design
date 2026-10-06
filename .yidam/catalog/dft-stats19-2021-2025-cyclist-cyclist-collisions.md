---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, collisions between two pedal cycles on cycleways and on the carriageway"
description: "Police-recorded injury collisions in Great Britain, 2021–2025, involving exactly two pedal cycles and no other vehicle: first points of impact, direction fields and severity where both cycles were on a cycleway or shared-use path, against both on the main carriageway."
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

Every collision with exactly two vehicle rows, both `vehicle_type` 1 "Pedal cycle". For each
vehicle, `vehicle_location_restricted_lane`, falling back to
`vehicle_location_restricted_lane_historic` where missing; `first_point_of_impact`;
`vehicle_direction_from` and `vehicle_direction_to`. For each collision,
`collision_severity`, `collision_injury_based` and `collision_year`. Counts are this
catalog's own tally.

Code labels, from the data guide: restricted lane 0 "On main carriageway (not in restricted
lane)", 5 "Cycleway or shared use footway (not part of main carriageway)"; first point of
impact 0 "Did not impact", 1 "Front", 2 "Back", 3 "Offside", 4 "Nearside", 9 unknown.
`escooter_flag` was 0 on every vehicle in the pairs. "Both on a cycleway" means both cycles
coded 5; "both on the carriageway" means both coded 0. The 496 other pairs (mixed or unknown
locations) are left out.

## Counts

| | Both on a cycleway | Both on the carriageway |
|---|---|---|
| Collisions | 87 | 369 |
| First impact known for both | 86 | 360 |
| Front to front | 54 (62.8% of known) | 102 (28.3%) |
| Front to back | 4 (4.7%) | 87 (24.2%) |
| Offside to nearside | 11 | 46 |
| Opposite directions by the direction fields | 37 (42.5%) | 61 (16.5%) |
| Same direction by the direction fields | 27 | 164 |

Odds ratio for front to front, cycleway against carriageway: 4.27 (2.61–6.99).

Of the 37 cycleway pairs on opposite headings, 33 were front to front; 10 of the 27 coded as
travelling the same way were also front to front.

Fatal or serious collisions, by reporting system:

| | Cycleway | Carriageway |
|---|---|---|
| Severity reporting (`collision_injury_based` 0) | 14 of 36 | 81 of 200 |
| Injury-code reporting (1) | 26 of 51 | 89 of 169 |

Mantel–Haenszel odds ratio, cycleway against carriageway: 0.93 (0.58–1.50). Within cycleways,
front to front against other impacts: 10 of 24 against 4 of 12, and 18 of 30 against 8 of 21;
MH odds ratio 1.98 (0.81–4.86).

Cycleway collisions by year, 2021–2025: 18, 13, 14, 19, 23.

## Defects noticed

- **Code 5 lumps cycle tracks with shared-use footways**, and nothing says whether a path is
  one-way or two-way, or how wide it is.
- **No exposure.** These are shares of injury collisions, not rates per meeting or per
  kilometre ridden.
- **Direction fields are noisy.** Ten pairs coded as going the same way struck front to
  front.
- **Small numbers.** 87 cycleway collisions in five years; the severity comparison has wide
  intervals.
- **Collisions with no injury, and cyclist-only falls with no second cycle, are missing.**
