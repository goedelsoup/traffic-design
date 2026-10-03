---
name: "Department for Transport — road safety open data (STATS19), collision and casualty files 2021–2025, pedestrian casualties at a central refuge with no other controls"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, in collisions coded at a central refuge with no other controls, against Zebra crossings and places with no crossing facility within 50 m; by pedestrian location, side crossed from, speed limit, road type, age and light."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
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

Department for Transport, *Road safety open data*, the collision and casualty files for the
last 5 years; the same release as
[pedestrian casualties by crossing type and darkness](dft-stats19-2021-2025-crossing-type-darkness.md),
whose central-refuge row this entry breaks down.

**What was read:** every collision row's `pedestrian_crossing`, `road_type`,
`speed_limit` and, in a later reading, `light_conditions`; every casualty row's `casualty_class`, `casualty_severity`,
`pedestrian_location`, `pedestrian_movement` and `age_of_casualty`. Pedestrians are casualty
class 3. Counts are by this catalog's own tally.

Code labels, from the data guide, sheet 1:
- `pedestrian_crossing` 17 "Central refuge - no other controls"; 13 "Zebra crossing"; 0 "No
  physical crossing facility within 50m". The guide marks this field "New field added with
  the 2024 data - data collected in or converted to the 2024 STATS19 specification".
- `pedestrian_location` 1 "Crossing on pedestrian crossing facility"; 4 "Crossing elsewhere
  within 50m. of pedestrian crossing"; 5 "In carriageway, crossing elsewhere"; 6 "On footway
  or verge"; 7 "On refuge, central island or central reservation"; 8 "In centre of
  carriageway - not on refuge, island or central reservation"; 9 "In carriageway, not
  crossing"; 10 "Unknown or other".
- `pedestrian_movement` 1 "Crossing from driver's nearside"; 2 "Crossing from nearside -
  masked by parked or stationary vehicle"; 3 "Crossing from driver's offside"; 4 "Crossing
  from offside - masked by  parked or stationary vehicle" (double space in the guide).
  Here nearside is 1 and 2, offside 3 and 4.
- `road_type` 3 "Dual carriageway"; 6 "Single carriageway". Killed or seriously injured
  (KSI) is casualty severity 1 or 2.

## All pedestrian casualties, by crossing code

| | Central refuge (17) | Zebra (13) | None within 50 m (0) |
|---|---:|---:|---:|
| Pedestrian casualties | 3,687 | 7,951 | 58,239 |
| Killed / serious / slight | 88 / 1,217 / 2,382 | 63 / 1,928 / 5,960 | 1,322 / 16,641 / 40,276 |
| Dual carriageway | 366 | 510 | 3,352 |
| 30 mph | 2,665 | 4,837 | 40,061 |
| 30 mph: killed / KSI | 52 / 914 | 42 / 1,251 | 603 / 11,892 |

**Central refuge by speed limit, casualties (killed, KSI).** 20 mph 663 (5, 218); 30 mph
2,665 (52, 914); 40 mph 266 (18, 121); 50 mph 47 (6, 23); 60 mph 39 (5, 25); 70 mph 7 (2,
4). Dual carriageway 366 (13, 150); single carriageway 2,828 (72, 1,006); roundabout 335 (3,
106).

## Where the pedestrian was, at central-refuge sites

| Pedestrian location | Casualties | KSI |
|---|---:|---:|
| 1 on crossing facility | 873 | 303 |
| 4 elsewhere within 50 m | 471 | 185 |
| 5 crossing elsewhere | 1,049 | 345 |
| 6 footway or verge | 216 | 70 |
| 7 on refuge, island or reservation | 251 | 97 |
| 8 in centre, not on refuge | 477 | 190 |
| 9 in carriageway, not crossing | 129 | 39 |
| 10 unknown or other | 211 | 73 |

Codes 2, 3 and −1 hold the other 10. At Zebra sites, location 7 held 18 and location 8 held
222; where there was no facility, 205 and 4,813.

Of the 251 on the refuge, 118 were coded crossing from the driver's offside, 71 from the
nearside, 12 stationary, 5 walking along, and 45 unknown or other. Of the 477 in the centre but not on the
refuge, 179 were from the offside, 203 from the nearside, and 34 walking along facing
traffic.

## Side crossed from

| | Central refuge | Zebra | None within 50 m |
|---|---:|---:|---:|
| From driver's nearside | 1,652 | 3,485 | 18,335 |
| — KSI / killed | 578 / 29 | 942 / 23 | 6,105 / 322 |
| From driver's offside | 1,165 | 2,449 | 11,743 |
| — KSI / killed | 425 / 36 | 589 / 17 | 4,114 / 264 |
| Movement unknown or other (9) | 657 | 1,687 | 18,798 |

## Side crossed from, by light

`light_conditions` 1 "Daylight"; 4 "Darkness - lights lit"; 5 "Darkness - lights unlit"; 6
"Darkness - no lighting"; 7 "Darkness - lighting unknown". Darkness here is codes 4–7.
Killed over casualties:

| | Refuge, offside | Refuge, nearside | None, offside | None, nearside |
|---|---:|---:|---:|---:|
| Daylight | 15 / 820 | 21 / 1,255 | 103 / 8,242 | 182 / 13,723 |
| Darkness | 21 / 345 | 8 / 397 | 161 / 3,501 | 140 / 4,612 |
| Daylight, aged 65+ | 12 / 186 | 12 / 259 | 71 / 1,460 | 107 / 2,073 |
| Darkness, aged 65+ | 11 / 61 | 5 / 59 | 68 / 587 | 40 / 666 |

At Zebras: daylight offside 8 / 1,603, nearside 15 / 2,512; darkness 9 / 846 and 8 / 973.

The reader computed odds ratios for death, offside against nearside, Mantel–Haenszel with
Robins–Breslow–Greenland 95% intervals, on strata of speed limit × road type × age band
(0–15, 16–64, 65+, unknown):
- Refuge, daylight: crude 1.09 (0.56–2.14); stratified 1.23 (0.60–2.51).
- Refuge, darkness: crude 3.15 (1.38–7.21); stratified 2.40 (0.97–5.95).
- No facility, daylight: 0.92 (0.71–1.18). No facility, darkness: 1.46 (1.13–1.87).
- Zebra, daylight: 0.96 (0.40–2.28). Zebra, darkness: 1.35 (0.51–3.60).
- Aged 65+, crude: refuge daylight 1.42 (0.62–3.23); refuge darkness 2.38 (0.77–7.32); no
  facility daylight 0.94 (0.69–1.28); no facility darkness 2.05 (1.36–3.08).
- All lights, refuge: stratified by speed × road type 1.84 (1.11–3.03); adding age and
  dark/daylight 1.60 (0.92–2.78).

A later reading split darkness by its `light_conditions` code. Killed over casualties,
offside / nearside, with the crude odds ratio for death where no cell is empty:

| Light | Refuge | No facility | Zebra |
|---|---|---|---|
| 4 Lights lit | 19 / 301; 7 / 355; 3.35 (1.39–8.08) | 105 / 2,957; 82 / 3,876; 1.70 (1.27–2.28) | 9 / 763; 7 / 880; 1.49 (0.55–4.02) |
| 5 Lights unlit | 0 / 9; 1 / 11 | 7 / 105; 6 / 170; 1.95 (0.64–5.98) | 0 / 28; 1 / 32 |
| 6 No lighting | 1 / 14; 0 / 10 | 45 / 243; 44 / 273; 1.18 (0.75–1.87) | 0 / 11; 0 / 13 |
| 7 Lighting unknown | 1 / 21; 0 / 21 | 4 / 196; 8 / 293; 0.74 (0.22–2.50) | 0 / 44; 0 / 48 |

At 30 mph only, lights lit: refuge 9 / 216 against 6 / 263, 1.86 (0.65–5.32); no facility
68 / 2,163 against 58 / 2,850, 1.56 (1.10–2.23).

## Age, of casualties with age recorded

| | Central refuge | Zebra | None within 50 m |
|---|---:|---:|---:|
| Casualties with age known | 3,626 | 7,775 | 56,990 |
| Aged 65 and over | 693 | 946 | 8,798 |
| 65 and over: killed / serious / slight | 50 / 342 / 301 | 30 / 382 / 534 | 475 / 3,515 / 4,808 |
| All killed (age known) | 88 | 63 | 1,322 |
| Single carriageway, 30 mph: all / aged 65+ | 2,068 / 393 | 4,030 / 496 | 35,409 / 5,545 |
| — aged 65+: KSI / killed | 207 / 27 | 223 / 17 | 2,532 / 270 |

## Defects noticed

- **No exposure.** No count of refuges, of pedestrians using them, or of traffic past them.
  These are casualty mixes, not risks per crossing.
- **The site, not the act.** Code 17 describes the place. Location 5 shows that many
  casualties at refuge sites were not crossing at the refuge itself.
- **Nearside and offside are relative to the striking driver.** Which half of the road the
  pedestrian was on is not recorded. Reading offside as the far half of a two-way road is an
  interpretation, and does not hold on one-way roads.
- **No refuge dimensions.** Nothing records the refuge's depth, width, kerb height or
  lighting.
- **Converted codes.** For 2021–2023 the crossing field is converted from older fields.
- **Severity is the police record.** The KSI split uses `casualty_severity`, not the adjusted
  severity columns.
