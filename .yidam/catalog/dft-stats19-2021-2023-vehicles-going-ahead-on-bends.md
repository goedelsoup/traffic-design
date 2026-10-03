---
name: "Department for Transport — road safety open data (STATS19), collision and vehicle files 2021–2023, vehicles going ahead on a left-hand or right-hand bend"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2023: every vehicle coded as going ahead on a left-hand bend, on a right-hand bend, or going ahead otherwise; collision severity, single-vehicle share, side the vehicle left the carriageway, front-to-front impacts, skidding, motorcycles, road, light and surface; head-on pairs on opposite bends and which vehicle skidded; and, from 2021–2025, overturning of cars and vans that left the carriageway, by object struck."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: collision file, last 5 years, as read (2021–2023 rows used)
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-last-5-years.csv
    description: vehicle file, last 5 years, as read (2021–2023 rows used)
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists and conversion sheet), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision and vehicle files for the
last 5 years; the same release as
[two-vehicle lane-change collisions](dft-stats19-2021-2025-lane-change-collisions.md).
Only 2021–2023 is used here, for the reason under *Why three years*.

**What was read:** every 2021–2023 vehicle row's `vehicle_manoeuvre_historic`,
`vehicle_type`, `vehicle_leaving_carriageway`, `hit_object_off_carriageway`,
`skidding_and_overturning` and `first_point_of_impact`; every 2021–2023 collision row's
`collision_severity`, `number_of_vehicles`, `urban_or_rural_area`, `speed_limit`,
`road_surface_conditions` and `light_conditions`. Counts are by this catalog's own tally.

Code labels, from the data guide:
- `vehicle_manoeuvre_historic` 16 "Going ahead left-hand bend", 17 "Going ahead right-hand
  bend", 18 "Going ahead other", each marked "data collected in the 2011 STATS19
  specification (or earlier)" (sheet 1). The conversion sheet (sheet 2) maps all three to
  `vehicle_manoeuvre` 19, "Going ahead". The 2024 specification therefore does not separate
  bends.
- `vehicle_leaving_carriageway` 0 "Did not leave carriageway"; 1 "Nearside"; 2 "Nearside and
  rebounded"; 3 "Straight ahead at junction"; 4 "Offside on to central reservation"; 5
  "Offside on to centrl res + rebounded" (sic); 6 "Offside - crossed central reservation"; 7
  "Offside"; 8 "Offside and rebounded". Here nearside is 1–2 and offside 4–8.
- `skidding_and_overturning` 1 "Skidded"; 2 "Skidded and overturned"; 5 "Overturned".
- `hit_object_off_carriageway` 4 "Tree"; 9 "Entered ditch"; 11 "Wall or fence".
- `first_point_of_impact` 1 is front. Motorcycles are `vehicle_type` 2, 3, 4, 5, 23 and 97;
  car is 9. Light 5 "Darkness - lights unlit", 6 "Darkness - no lighting". Surface 2 "Wet or
  damp", 4 "Frost or ice". Urban or rural 2 "Rural".

**Why three years.** The historic manoeuvre field is filled for nearly all 2021–2023 vehicle
rows but thins after: rows with it missing (−1) numbered 1,339, 2,320 and 2,415 in 2021–2023,
then 110,561 in 2024 and 161,547 in 2025.

## Vehicles, 2021–2023

Each row is a vehicle; collision-level fields are those of its collision.

| | Left-hand bend (16) | Right-hand bend (17) | Going ahead other (18) |
|---|---:|---:|---:|
| Vehicles | 14,863 | 16,910 | 262,385 |
| Collision fatal / serious / slight | 546 / 4,683 / 9,634 | 612 / 5,140 / 11,158 | 5,090 / 60,683 / 196,612 |
| In a single-vehicle collision | 4,928 | 6,257 | 48,325 |
| — fatal / serious / slight | 172 / 1,685 / 3,071 | 226 / 2,022 / 4,009 | 1,370 / 15,035 / 31,920 |
| Did not leave carriageway | 9,931 | 10,703 | 229,473 |
| Left to nearside (1, 2) | 2,133 | 4,601 | 19,343 |
| — fatal / serious | 101 / 678 | 228 / 1,544 | 841 / 5,830 |
| Left to offside (4–8) | 2,651 | 1,462 | 10,863 |
| — fatal / serious | 140 / 963 | 65 / 431 | 456 / 3,120 |
| Hit an object off the carriageway | 3,317 | 4,237 | 18,918 |
| — tree / ditch / wall or fence | 754 / 424 / 713 | 1,039 / 552 / 883 | 3,455 / 1,702 / 3,859 |
| Skidded (1) / skidded and overturned (2) / overturned (5) | 2,910 / 987 / 963 | 2,804 / 1,192 / 1,227 | 17,988 / 5,441 / 9,388 |
| Rural | 9,900 | 11,287 | 97,474 |
| 60 mph | 5,654 | 6,564 | 33,686 |
| 30 mph | 5,057 | 5,853 | 139,074 |
| Wet or damp / frost or ice | 4,596 / 465 | 5,431 / 620 | 62,751 / 3,536 |
| Darkness, unlit or no lighting (5, 6) | 106 + 2,099 | 144 + 2,615 | 1,973 + 14,891 |
| Car | 10,421 | 12,068 | 170,555 |

**Motorcycles.**

| | Left-hand bend | Right-hand bend | Going ahead other |
|---|---:|---:|---:|
| Motorcycles | 2,139 | 1,897 | 25,302 |
| — collision fatal / serious / slight | 146 / 1,100 / 893 | 102 / 951 / 844 | 647 / 9,417 / 15,238 |
| — in a single-vehicle collision | 878 | 1,039 | 4,602 |

**Two-vehicle collisions** (two vehicle rows), from the bend vehicle's side:

| | Left-hand bend | Right-hand bend | Going ahead other |
|---|---:|---:|---:|
| Vehicles in two-vehicle collisions | 8,366 | 9,090 | 172,101 |
| Both vehicles' first impact at the front | 3,482 | 3,608 | 36,496 |
| — fatal / serious / slight | 185 / 1,237 / 2,060 | 160 / 1,246 / 2,202 | 990 / 10,013 / 25,493 |

## Head-on pairs on bends, who skidded, 2021–2023

A later reading (2026-10-03) took two-vehicle collisions in 2021–2023 in which one vehicle
was coded going ahead on a left-hand bend (16), the other on a right-hand bend (17), and both
were first struck at the front (`first_point_of_impact` 1). It added each vehicle's
`vehicle_direction_from` and `vehicle_direction_to` (1 "North" to 8 "North West"; 0
"Parked", 9 unknown and −1 left out) and kept pairs in which the left-hand bend vehicle came
from within one compass point of where the other was going, that is, travelling in opposite
directions. Skidded here is `skidding_and_overturning` 1 or 2; "other" is any vehicle that is
neither a car (9) nor a motorcycle.

| Left-hand bend / right-hand bend | Pairs | Left-hand vehicle skidded | Right-hand vehicle skidded | Only left skidded / only right / both / neither |
|---|---:|---:|---:|---|
| Car / car | 1,280 | 230 (18.0%) | 143 (11.2%) | 154 / 67 / 76 / 983 |
| Motorcycle / car | 185 | 71 (38.4%) | 18 (9.7%) | 61 / 8 / 10 / 106 |
| Car / motorcycle | 50 | 4 (8.0%) | 12 (24.0%) | 3 / 11 / 1 / 35 |
| Car / other | 295 | | | 35 / 20 / 17 / 223 |
| Other / car | 231 | | | 29 / 15 / 13 / 174 |

Code 5 "Overturned" without a skid: riders on the left-hand bend 11 of 185, on the
right-hand bend 1 of 50. Before the direction check there were 197 motorcycle / car pairs
and 55 car / motorcycle pairs; 1,378 car / car.

## Run-offs and overturning, 2021–2025

A later reading (2026-10-03) went beyond the bend subset. It took every car, taxi or van
(`vehicle_type` 9, 8 and 19) in 2021–2025 that left the carriageway, whatever its manoeuvre.
It read `hit_object_off_carriageway` (0 "None", 4 "Tree", 9 "Entered ditch", 10 "Other
permanent object", 11 "Wall or fence") and `skidding_and_overturning` (1 "Skidded",
2 "Skidded and overturned", 4 "Jackknifed and overturned", 5 "Overturned"). Overturned is
codes 2, 4 and 5. Rows coded unknown or missing on leaving, object or skidding are left
out. Speed limit is the collision's: 50–70 mph against 20–40 mph.

| Left the carriageway | 50–70 mph: overturned | of which skidded first | 20–40 mph: overturned |
|---|---:|---:|---:|
| Hit nothing off the road | 3,286 / 16,502 (19.9%) | 1,573 | 1,174 / 17,378 (6.8%) |
| Entered ditch | 1,119 / 3,564 (31.4%) | 586 | 188 / 717 (26.2%) |
| Tree | 1,510 / 6,224 (24.3%) | 778 | 430 / 2,953 (14.6%) |
| Wall or fence | 1,006 / 3,224 (31.2%) | 516 | 636 / 7,003 (9.1%) |
| Other permanent object | 1,336 / 3,670 (36.4%) | 630 | 488 / 3,711 (13.2%) |
| Any object | 6,442 / 24,080 (26.8%) | 3,162 | 2,673 / 21,991 (12.2%) |

"Skidded first" is code 2. Code 5 "Overturned" without a skid was 1,707 of the 3,286 that
hit nothing at 50–70 mph.

## Defects noticed

- **No exposure.** Nothing counts vehicles through bends, or bends at all. These are
  casualty-collision mixes, not risks per bend or per vehicle-kilometre.
- **Vehicles, not collisions.** A collision with two vehicles both coded on a bend counts
  twice, and its severity is attached to each.
- **Severity is the collision's, the worst casualty's.** It does not say who was hurt.
- **Handedness.** Great Britain drives on the left, so a vehicle on a left-hand bend has the
  opposing lane on the outside of the bend, and on a right-hand bend the verge.
- **No geometry.** No radius, superelevation, sight distance or warning sign is recorded.
- **Front-to-front is a proxy.** Both first impacts at the front includes some collisions
  that were not head-on, and the opposing vehicle's direction is not checked.
- **No roadside record.** Nothing records the ground, slope or width beside the road, so
  "hit nothing" may be open grass, a verge or an embankment.
- **Skidding is not position.** Nothing records which vehicle crossed the centre line. A
  skid marks hard braking or lost grip, which either driver may show whoever crossed.
- **Only three years.** 2024 and 2025 cannot be split by bend side with this field.
