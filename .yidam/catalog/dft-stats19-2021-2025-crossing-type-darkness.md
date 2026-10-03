---
name: "Department for Transport — road safety open data (STATS19), collision and casualty files 2021–2025, pedestrian casualties by crossing facility and light conditions"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, in collisions coded at a Zebra crossing, a pedestrian light crossing, a pedestrian phase at a traffic signal, a central refuge, or no crossing facility within 50 m; split by daylight and darkness and by severity."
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
[crashes in high winds](dft-stats19-2021-2025-high-winds.md).

**What was read:** every collision row's `pedestrian_crossing`, `light_conditions` and
`speed_limit`, later `urban_or_rural_area`; every casualty row's `casualty_class`, `casualty_severity` and `age_of_casualty`. Pedestrians are
casualty class 3. Counts are by this catalog's own tally.

Code labels, from the data guide, sheet 1: crossing 13 "Zebra crossing"; 14 "Pedestrian light
crossing (pelican or puffin or toucan or similar)"; 15 "Pedestrian phase at traffic signal";
17 "Central refuge - no other controls"; 0 "No physical crossing facility within 50m". The
guide marks this field "New field added with the 2024 data - data collected in or converted to
the 2024 STATS19 specification". Light 1 "Daylight"; darkness is codes 4 "Darkness - lights
lit", 5 "Darkness - lights unlit", 6 "Darkness - no lighting" and 7 "Darkness - lighting
unknown". Killed or seriously injured (KSI) is casualty severity 1 or 2.

| Crossing code | Daylight casualties | KSI | Darkness casualties | KSI | Darkness share |
|---|---:|---:|---:|---:|---:|
| 13 Zebra | 5,546 | 1,295 (23.4%) | 2,405 | 696 (28.9%) | 30.2% |
| 14 Light crossing | 6,743 | 2,156 (32.0%) | 3,137 | 1,325 (42.2%) | 31.8% |
| 15 Phase at signal | 5,331 | 1,623 (30.4%) | 2,815 | 1,122 (39.9%) | 34.6% |
| 17 Central refuge | 2,668 | 895 (33.5%) | 1,019 | 410 (40.2%) | 27.6% |
| 0 None within 50 m | 42,404 | 11,875 (28.0%) | 15,835 | 6,088 (38.4%) | 27.2% |

One code 14 casualty had light conditions missing. Pedestrians killed at Zebra crossings: 31
in daylight, 32 in darkness; at light crossings 104 and 108.

- **Speed limit of the Zebra and light-crossing casualties:** Zebra, 20 mph 3,012, 30 mph
  4,837, 40 mph 89, higher 13; light crossing, 20 mph 2,261, 30 mph 6,896, 40 mph 653,
  higher 71.
- **On 30 mph roads only:** Zebra, daylight 3,381 with 803 KSI (23.8%), darkness 1,456 with
  448 (30.8%); light crossing, daylight 4,737 with 1,502 (31.7%), darkness 2,158 with 898
  (41.6%).

- **Zebra and light crossings by lighting.** Darkness split into code 4 (lights lit), codes 5
  and 6 (lights unlit or no lighting) and code 7 (lighting unknown):

  | Crossing | Daylight | Dark, lit | Dark, unlit or none | Dark, unknown |
  |---|---:|---:|---:|---:|
  | Zebra, casualties (KSI) | 5,546 (1,295; 23.4%) | 2,152 (620; 28.8%) | 111 (45; 40.5%) | 142 (31; 21.8%) |
  | Light crossing, casualties (KSI) | 6,743 (2,156; 32.0%) | 2,900 (1,228; 42.3%) | 106 (54; 50.9%) | 131 (43; 32.8%) |

- **By speed limit and lighting, KSI share.** Zebra on 20 mph roads: daylight 471 of 2,106
  (22.4%), dark and lit 202 of 819 (24.7%), dark and unlit 17 of 37. Zebra on 30 mph roads:
  803 of 3,381 (23.8%), 401 of 1,293 (31.0%), 27 of 73. Light crossing on 20 mph: 454 of
  1,519 (29.9%), 282 of 700 (40.3%); on 30 mph: 1,502 of 4,737 (31.7%), 834 of 1,989 (41.9%). These
  dark-and-lit shares exclude unlit and unknown lighting, so they differ from the all-darkness
  shares above.
- **By pedestrian age, KSI share, daylight against all darkness.** Zebra: aged 0–15, 264 of
  1,367 (19.3%) against 70 of 267 (26.2%); 16–64, 698 of 3,295 (21.2%) against 529 of 1,900
  (27.8%); 65 and over, 319 of 755 (42.3%) against 93 of 191 (48.7%). Light crossing: 0–15,
  26.9% against 32.2%; 16–64, 31.4% against 41.3%; 65 and over, 474 of 1,013 (46.8%) against
  227 of 366 (62.0%). Age is `age_of_casualty`; rows with age missing are left out.
- **Unlit against lit, by speed limit and area (read 2026-10-03).** Zebra pedestrian
  casualties in darkness, killed or seriously injured over all, by `speed_limit` and
  `urban_or_rural_area` (1 "Urban", 2 "Rural"), lights unlit or none (codes 5, 6) against lit
  (code 4):

  | Zebra stratum | Unlit or none | Lit |
  |---|---:|---:|
  | 20 mph, urban | 16 / 35 | 194 / 797 |
  | 20 mph, rural | 1 / 2 | 7 / 21 |
  | 30 mph, urban | 25 / 70 | 386 / 1,236 |
  | 30 mph, rural | 2 / 3 | 15 / 57 |
  | 40 mph, rural | 1 / 1 | 1 / 3 |

  Mantel–Haenszel odds ratio for KSI, unlit against lit, with Robins–Breslow–Greenland 95%
  limits, by this catalog's arithmetic: strata of speed limit by area, 1.66 (1.12–2.45);
  adding pedestrian age band (0–15, 16–64, 65 and over, unknown), 1.59 (1.07–2.37). Light
  crossings, same method: 1.36 (0.92–2.01), and 1.24 (0.82–1.86) with age; their unlit
  casualties number 106, 65 of them on 30 mph urban roads. Zebra and light crossings
  together, crossing type as a further stratum, 1.40 (1.05–1.86). The four coded crossing
  types 13, 14, 15 and 17 together, 1.35 (1.08–1.70). Speed limit and area come from the
  collision row; the two urban Zebra strata hold 105 of the 111 unlit casualties. Age band
  uses the casualty row's `age_of_casualty`.

## Defects noticed

- **No beacon field.** The files say a crossing was a Zebra, not whether its globes were lit,
  working or present; Zebras exempt from globes are counted with the rest.
- **Converted codes.** For 2021–2023 the crossing field is converted from the older
  `pedestrian_crossing_physical_facilities_historic` field rather than collected under the
  2024 specification.
- **No exposure.** There is no count of pedestrians crossing in daylight or darkness, so the
  darkness share is the make-up of casualties, not a rate.
- **Severity is the police record.** The KSI split uses `casualty_severity`, not the adjusted
  severity columns.
