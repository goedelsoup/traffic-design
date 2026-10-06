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

## Wet with and without rain

A later reading split the wet-or-damp surface (`road_surface_conditions` 2) by
`weather_conditions`: 1 "Fine no high winds" and 2 "Raining no high winds", against a dry
surface in fine weather. Skidding is `skidding_and_overturning` 1 or 2, with codes 9 and −1
dropped, so the shares run slightly above the table above. Mantel–Haenszel odds ratios
(OR) are stratified by urban or rural area × speed limit × daylight (light code 1) against
darkness (codes 4–7).

| 2021–2025 vehicles | Skidded | Share |
|---|---:|---:|
| Dry, fine | 38,037 of 597,540 | 6.37% |
| Wet, fine | 9,962 of 90,155 | 11.05% |
| Wet, raining | 10,682 of 88,144 | 12.12% |
| Dry, raining | 136 of 2,053 | 6.62% |

- **Odds ratios, all vehicles.** Wet and fine against dry and fine: crude 1.83 (1.79–1.87),
  MH 1.54 (1.50–1.57). Wet and raining against dry and fine: crude 2.03 (1.98–2.08), MH 1.83
  (1.78–1.87). Wet and raining against wet and fine: crude 1.11 (1.08–1.14), MH 1.20
  (1.16–1.23).
- **Cars only** (`vehicle_type` 9). MH 1.60 (1.56–1.65), 2.00 (1.95–2.06) and 1.26
  (1.21–1.30) for the same three comparisons.
- **By light, rain on a wet road against no rain.** Daylight 11.9% against 10.7%, OR 1.13
  (1.09–1.18); darkness 12.4% against 11.5%, OR 1.08 (1.03–1.13).
- **Left the carriageway** (`vehicle_leaving_carriageway` other than 0, 9, −1). Wet and fine
  against dry and fine MH 1.24 (1.21–1.27); rain on a wet road against no rain MH 1.04
  (1.01–1.07).
- **Collisions.** Dry and fine 354,164, killed or seriously injured (KSI) 24.6%, one vehicle
  27.6%. Wet and fine 52,297, KSI 26.6%, one vehicle 32.3%. Wet and raining 53,468, KSI
  24.1%, one vehicle 33.0%. Other weather codes on a wet surface hold 14,807 collisions.

## Flood against wet, by daylight and darkness

A later reading (2026-10-04) split collision severity by `light_conditions`: daylight is code
1, darkness codes 4–7; other codes are left out. Killed or seriously injured (KSI) is
collision severity 1 or 2. Odds ratios are the reader's, flood against wet or damp.

| | Flood KSI | Wet KSI | Dry KSI |
|---|---:|---:|---:|
| Daylight, all roads | 102 of 371 (27.5%) | 15,178 of 65,474 (23.2%) | 68,672 of 290,973 (23.6%) |
| Darkness, all roads | 113 of 416 (27.2%) | 15,393 of 55,095 (27.9%) | 22,226 of 83,284 (26.7%) |
| Daylight, rural 60/70 mph | 75 of 236 (31.8%) | 4,066 of 14,447 (28.1%) | 14,615 of 44,343 (33.0%) |
| Darkness, rural 60/70 mph | 64 of 254 (25.2%) | 3,643 of 11,030 (33.0%) | 4,107 of 11,848 (34.7%) |

- **Rural 60/70 mph, flood against wet.** Daylight OR 1.19 (0.90–1.57); darkness 0.68
  (0.51–0.91); darkness over daylight 0.57 (0.39–0.85).
- **All roads, Mantel–Haenszel by area × limit.** Daylight 1.17 (0.93–1.47); darkness 0.85
  (0.68–1.06).
- **Darkness by lighting, all roads.** Lit: flood 36 of 127 (28.3%), wet 10,149 of 38,768
  (26.2%). No street lighting: flood 73 of 268 (27.2%), wet 4,276 of 12,484 (34.3%).
- **Flood collisions by light.** Daylight 371, of which 211 (56.9%) involved one vehicle, and
  45.2% of vehicles skidded; darkness 416, 64.2% and 49.9%.

## Flood against wet on rural fast roads, by light code and motorcycles

A later reading (2026-10-06) split the rural 60/70 mph rows by each `light_conditions` code and
by whether any vehicle was a motorcycle (`vehicle_type` 2, 3, 4, 5, 23 or 97). KSI is collision
severity 1 or 2. Mantel–Haenszel odds ratios, flood against wet, always stratify by
`collision_injury_based`.

| Light code | Flood KSI | Flood with a motorcycle | Wet KSI | Wet with a motorcycle |
|---|---:|---:|---:|---:|
| 1 Daylight | 75 of 236 (31.8%) | 5 (2.1%) | 4,066 of 14,447 (28.1%) | 1,416 (9.8%) |
| 4 Dark, lights lit | 7 of 43 (16.3%) | 1 | 550 of 2,158 (25.5%) | 175 (8.1%) |
| 6 Dark, no lighting | 57 of 204 (27.9%) | 7 (3.4%) | 2,911 of 8,253 (35.3%) | 491 (5.9%) |

Codes 5 and 7 hold 7 flood and 619 wet collisions.

- **Without a motorcycle.** Wet: daylight 3,333 of 13,031 (25.6%), dark lit 471 of 1,983
  (23.8%), dark unlit 2,651 of 7,762 (34.2%). Flood: daylight 70 of 231 (30.3%), dark lit 7 of
  42 (16.7%), dark unlit 55 of 197 (27.9%). With a motorcycle, wet collisions were 51.8% KSI by
  day and 51.7% in the dark.
- **Dark with no lighting, flood against wet.** OR 0.71 (0.52–0.97), and the same with
  motorcycles stratified.
- **Flood against wet, MH.** Daylight: injury-based only 1.17 (0.88–1.54); plus motorcycle
  1.30 (0.98–1.72); plus motorcycle, one vehicle, rain (weather 2 or 5), limit and light code
  1.50 (1.13–2.00). Darkness: 0.67 (0.50–0.89), 0.69 (0.52–0.92) and 0.73 (0.55–0.98). The day
  over dark ratio of odds ratios is 1.74 (1.17–2.60) on the first strata and 2.04 (1.36–3.08)
  on the full set, the reader's, from the log standard errors.
- **Fatal.** Flood 8 of 236 by day and 7 of 254 in the dark; wet 412 of 14,447 (2.9%) and 503
  of 11,030 (4.6%).

## Defects noticed

- **No exposure.** No count of vehicle-kilometres driven on flooded roads, so the table
  compares crash mixes, not risks.
- **Depth threshold only.** The code marks flood over 3 cm; depth, length of the flooded
  stretch and speed through it are not recorded.
- **One value per collision.** The guide gives one surface code per collision; how it is
  judged is not stated, and a road that had drained by the time it was judged could be coded
  wet.
- **"Fine" on a wet road.** A wet surface in fine weather may be a road still wet after rain
  had stopped, so falling rain shortly before the collision is not ruled out; weather and
  surface are each one code per collision, recorded by the reporting officer.
