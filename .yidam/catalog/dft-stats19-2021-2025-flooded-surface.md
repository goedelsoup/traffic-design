---
name: "Department for Transport — road safety open data (STATS19), collision and vehicle files 2021–2025, collisions on a flooded road surface"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025, by road surface condition, comparing flood over 3 cm deep with wet or damp and dry; severity, vehicles involved, area, speed limit, light, weather, and vehicles that skidded or left the carriageway."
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
[crossing type and darkness](dft-stats19-2021-2025-crossing-type-darkness.md).

**What was read:** every collision row's `road_surface_conditions`, `collision_severity`,
`number_of_vehicles`, `urban_or_rural_area`, `speed_limit`, `light_conditions`,
`weather_conditions` and `date`; every vehicle row's `skidding_and_overturning` and
`vehicle_leaving_carriageway`, joined to its collision's surface condition. Counts are by this
catalog's own tally.

Code labels, from the data guide, sheet 1: `road_surface_conditions` 1 "Dry", 2 "Wet or damp",
5 "Flood over 3cm. deep". `skidding_and_overturning` 1 "Skidded", 2 "Skidded and overturned".
`vehicle_leaving_carriageway` 0 "Did not leave carriageway"; codes 1 to 8 are the ways of
leaving it, nearside, straight ahead at a junction or offside. `weather_conditions` 2 "Raining
no high winds", 5 "Raining + high winds". `urban_or_rural_area` 2 "Rural". Light conditions 4
to 7 are the darkness codes.

| 2021–2025 collisions | Flood (5) | Wet or damp (2) | Dry (1) |
|---|---:|---:|---:|
| Collisions | 788 | 120,572 | 374,268 |
| Fatal / serious / slight | 22 / 193 / 573 | 2,105 / 28,467 / 90,000 | 5,320 / 85,580 / 283,368 |
| Killed or serious | 27.3% | 25.4% | 24.3% |
| Fatal | 2.8% | 1.7% | 1.4% |
| One vehicle | 478 (60.7%) | 40,022 (33.2%) | 104,114 (27.8%) |
| Rural | 618 (78.4%) | 46,249 (38.4%) | 115,997 (31.0%) |
| 60 or 70 mph limit | 530 (67.3%) | 27,120 (22.5%) | 60,041 (16.0%) |
| Darkness | 416 (52.8%) | 55,095 (45.7%) | 83,284 |
| Raining (2 or 5) | 648 (82.2%) | 58,324 | 1,391 |

Rural collisions under a 60 or 70 mph limit only: flood 15 fatal, 124 serious, 351 slight,
killed or serious 139 of 490 (28.4%); wet 7,709 of 25,478 (30.3%); dry 18,724 of 56,197
(33.3%). One-vehicle collisions only, killed or serious: flood 142 of 478 (29.7%); wet 13,185
of 40,022 (32.9%); dry 33,334 of 104,114 (32.0%).

| 2021–2025 vehicles | Flood | Wet or damp | Dry |
|---|---:|---:|---:|
| Vehicles | 1,144 | 216,095 | 688,303 |
| Skidded, or skidded and overturned (1, 2) | 491 (42.9%) | 23,816 (11.0%) | 39,432 (5.7%) |
| Left the carriageway (1 to 8) | 494 (43.2%) | 30,144 (13.9%) | 62,315 (9.1%) |

Flood collisions by year, 2021 to 2025: 135, 131, 179, 192, 151. By month they ranged from 24
(April) to 136 (December).

## Defects noticed

- **No exposure.** No count of vehicle-kilometres driven on flooded roads, so the table
  compares crash mixes, not risks.
- **Depth threshold only.** The code marks flood over 3 cm; depth, length of the flooded
  stretch and speed through it are not recorded.
- **One value per collision.** The guide gives one surface code per collision; how it is
  judged is not stated, and a road that had drained by the time it was judged could be coded
  wet.
