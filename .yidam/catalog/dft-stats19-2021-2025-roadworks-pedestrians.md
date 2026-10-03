---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, pedestrian casualties in collisions at roadworks"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, in collisions whose special condition at the site was coded roadworks, against those with no special condition; road maintenance workers set apart; by pedestrian location, movement and severity, with odds ratios stratified by urban or rural area and speed limit."
type: dataset
obtained: true
retrieved: 2026-10-03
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
[pedestrian casualties in the zig-zag lines](dft-stats19-2021-2025-zig-zag-pedestrians.md),
whose scope statement ("personal injury collisions on public roads that are reported to the
police") applies here too.

## What was read

Every collision row's `special_conditions_at_site`, `urban_or_rural_area` and `speed_limit`;
every pedestrian casualty row's (`casualty_class` 3) `pedestrian_road_maintenance_worker`,
`pedestrian_location`, `pedestrian_movement` and `casualty_severity`, joined by
`collision_index`. Counts are this catalog's own tally.

Code labels, from the data guide, sheet `2024_code_list`:
- `special_conditions_at_site` 4 "Roadworks"; 0 "None".
- `pedestrian_road_maintenance_worker` 0 "No / Not applicable", 1 "Yes", 2 "Not Known",
  3 "Probable". Workers are code 1 or 3; no casualty here was coded 3.
- `pedestrian_location` 1 "Crossing on pedestrian crossing facility"; 4 "Crossing elsewhere
  within 50m. of pedestrian crossing"; 5 "In carriageway, crossing elsewhere"; 6 "On footway
  or verge"; 9 "In carriageway, not crossing".
- `pedestrian_movement` 5 "In carriageway, stationary - not crossing  (standing or playing)"
  and 6, the same masked by a parked or stationary vehicle (double spaces in the guide); 7
  "Walking along in carriageway, facing traffic"; 8 "Walking along in carriageway, back to
  traffic".
- Killed or seriously injured (KSI) is `casualty_severity` 1 or 2.

## Roadworks against no special condition

Pedestrian casualties at roadworks: 740, of whom 222 were coded road maintenance workers (4
killed, 55 serious). Where no special condition was coded, 452 of 62,165 were workers. The
comparison below leaves workers out: 518 pedestrians at roadworks (12 killed, 169 serious,
337 slight; 471 urban) against 61,713 with no special condition (1,266 killed, 17,444
serious, 43,003 slight; 54,017 urban).

The reader computed Mantel–Haenszel odds ratios, roadworks against none, with
Robins–Breslow–Greenland 95% intervals, on strata of urban or rural × speed limit.

| Pedestrian | Roadworks | None | Odds ratio (95% CI) |
|---|---:|---:|---|
| 9 In carriageway, not crossing | 56 (10.8%) | 6,648 (10.8%) | 1.02 (0.77–1.36) |
| 1 On a crossing facility | 110 (21.2%) | 10,370 (16.8%) | 1.28 (1.03–1.58) |
| 4 Crossing within 50 m of a facility | 55 (10.6%) | 3,695 (6.0%) | 1.84 (1.38–2.44) |
| 5 Crossing elsewhere | 169 (32.6%) | 22,694 (36.8%) | 0.85 (0.70–1.02) |
| 6 On footway or verge | 53 (10.2%) | 7,928 (12.8%) | 0.79 (0.60–1.05) |
| Movement 5–8, in carriageway not crossing | 71 (13.7%) | 7,230 (11.7%) | 1.25 (0.97–1.62) |
| Killed or seriously injured | 181 (34.9%) | 18,710 (30.3%) | 1.20 (1.00–1.44) |

Walking along the carriageway, movement 7 or 8: 35 at roadworks (6.8%) against 3,430
(5.6%).

## Defects noticed

- **No exposure.** Nothing counts pedestrians passing works, or works on the network. These
  are mixes of the injured, not risks.
- **The code describes the site, not the footway.** Roadworks may be in the carriageway, on
  the footway or beside the road; the record does not say whether a footway was closed or a
  temporary walkway provided.
- **Small numbers.** 518 non-worker casualties over five years, 12 of them killed.
- **Severity is the police record.** The KSI split uses `casualty_severity`, not the adjusted
  severity columns.
- **Converted codes.** For 2021–2023 fields are converted to the 2024 specification.
