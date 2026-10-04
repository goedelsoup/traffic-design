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
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-last-5-years.csv
    description: vehicle file, last 5 years, read for the driver-age section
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

## All pedestrian casualties, by lighting and speed limit

A later reading (2026-10-03) took every pedestrian casualty, whatever the crossing code, in
daylight (light code 1), lit darkness (4) and unlit darkness (5 and 6 pooled). Lighting
unknown (7) is left out. Fatal is casualty severity 1.

| Speed limit | Daylight: killed | Dark, lit: killed | Dark, unlit or none: killed |
|---|---:|---:|---:|
| 20 mph | 137 / 17,411 (0.8%) | 81 / 5,935 (1.4%) | 4 / 338 (1.2%) |
| 30 mph | 500 / 45,730 (1.1%) | 424 / 15,247 (2.8%) | 31 / 1,166 (2.7%) |
| 40 mph | 79 / 2,374 (3.3%) | 98 / 1,007 (9.7%) | 32 / 228 (14.0%) |
| 50 mph | 25 / 423 (5.9%) | 27 / 151 (17.9%) | 38 / 177 (21.5%) |
| 60 mph | 70 / 1,142 (6.1%) | 10 / 74 (13.5%) | 108 / 548 (19.7%) |
| 70 mph | 56 / 219 (25.6%) | 28 / 83 (33.7%) | 141 / 265 (53.2%) |
| All | 867 / 67,300 (1.3%) | 668 / 22,497 (3.0%) | 354 / 2,722 (13.0%) |

Indirectly standardised over speed limit by urban or rural area, by this catalog's
arithmetic: unlit against lit, 354 deaths against 247.6 expected at lit rates (1.43); for
killed or seriously injured, 1,413 against 1,299.0 (1.09). Lit darkness against daylight,
668 deaths against 279.3 (2.39). Unlit against lit on 20–50 mph roads only, 105 deaths
against 98.1 (1.07).

## Side crossed from, by road type and lighting

A later reading (2026-10-03) took every pedestrian casualty crossing the road
(`pedestrian_movement` 1–2, from the driver's nearside; 3–4, from the offside, masked or not)
and joined the collision's `road_type` (6 "Single carriageway", 3 "Dual carriageway") and
`light_conditions` (1 "Daylight"; 4 "Darkness - lights lit"; 5 "Darkness - lights unlit" and
6 "Darkness - no lighting" counted together as unlit).

| Road | Light | Nearside | Offside | Offside share | Odds of offside, against daylight |
|---|---|---:|---:|---:|---|
| Single | Daylight | 20,364 | 12,368 | 37.8% | — |
| Single | Dark, lit | 6,348 | 4,902 | 43.6% | 1.27 (1.22–1.33) |
| Single | Dark, unlit | 499 | 382 | 43.4% | 1.26 (1.10–1.44) |
| Dual | Daylight | 2,243 | 1,410 | 38.6% | — |
| Dual | Dark, lit | 1,021 | 783 | 43.4% | 1.22 (1.09–1.37) |
| Dual | Dark, unlit | 83 | 72 | 46.5% | 1.38 (1.00–1.91) |

Odds ratios and Woolf 95% intervals by the reader.

## Pedestrian casualties by age and speed limit

A later reading (2026-10-03) took every pedestrian casualty, whatever the crossing code and
light, by `age_of_casualty` in three groups, 0–14, 15–59 and 70 and over, and the collision's
`speed_limit`. Of 94,398 pedestrian casualties, 10,034 had no age or were aged 60–69 and are
left out. Killed over casualties, then the KSI share:

| Speed limit | 0–14 | 15–59 | 70+ |
|---|---|---|---|
| 20 mph | 15 / 4,792 (0.31%); 24.1% | 82 / 14,103 (0.58%); 25.0% | 90 / 2,542 (3.54%); 45.9% |
| 30 mph | 47 / 15,195 (0.31%); 27.0% | 378 / 34,543 (1.09%); 27.5% | 412 / 7,090 (5.81%); 48.7% |
| 40 mph | 7 / 681 (1.03%); 34.8% | 120 / 2,323 (5.17%); 42.6% | 57 / 316 (18.04%); 66.5% |
| 50–70 mph | 9 / 210 (4.3%) | 384 / 2,308 (16.6%) | 70 / 260 (26.9%) |

The reader's odds ratios for death, higher limit against lower, Mantel–Haenszel over urban or
rural area (`urban_or_rural_area` 1 or 2), Robins–Breslow–Greenland intervals; the ratio of
odds ratios, children against 15–59, is crude with a Woolf interval:

| Comparison | 0–14 | 15–59 | 70+ | Children / 15–59 |
|---|---|---|---|---|
| 30 against 20 mph | 0.96 (0.53–1.72) | 1.89 (1.49–2.41) | 1.69 (1.34–2.13) | 0.52 (0.28–0.98) |
| 40 against 30 mph | 3.04 (1.34–6.91) | 4.81 (3.86–6.00) | 3.63 (2.67–4.93) | 0.68 (0.30–1.55) |
| 40+ against 20–30 mph | 4.86 (2.64–8.95) | 11.24 (9.29–13.61) | 5.15 (4.04–6.56) | 0.46 (0.26–0.81) |

For killed or seriously injured, 30 against 20 mph was 1.16 (1.08–1.25) for children, 1.15
(1.09–1.20) for 15–59 and 1.13 (1.03–1.24) for 70+; 40 against 30 was 1.43, 2.00 and 2.14.
At the same limit, a child casualty's crude odds of death against 15–59 were 0.54
(0.31–0.93) at 20 mph, 0.28 (0.21–0.38) at 30 and 0.19 (0.09–0.41) at 40.

## Car drivers aged 70 and over, by lighting

A later reading added the vehicle file. Cases: car drivers (`vehicle_type` 9) in collisions
with one vehicle in which a pedestrian (`casualty_class` 3) was a casualty of that vehicle.
Controls: car drivers in collisions of two or more vehicles with no pedestrian casualty.
Drivers 70 and over (`age_of_driver`) against 30–59. Light: `light_conditions` 1
"Daylight", 4 "Darkness - lights lit", and 5 "Darkness - lights unlit" with 6 "Darkness -
no lighting" pooled as unlit. Mantel–Haenszel odds ratios (OR) are stratified by speed limit
× urban or rural area; ratios of ORs use the crude tables.

| Light | 70+ cases / controls | 30–59 cases / controls | Crude OR | MH OR |
|---|---|---|---|---|
| Daylight | 4,359 / 31,288 | 19,245 / 183,508 | 1.33 (1.28–1.38) | 1.49 (1.44–1.55) |
| Dark, lit | 804 / 3,251 | 6,127 / 48,217 | 1.95 (1.79–2.11) | 2.02 (1.85–2.19) |
| Dark, unlit | 111 / 1,601 | 782 / 12,639 | 1.12 (0.91–1.38) | 1.23 (0.99–1.53) |

- **Ratios of ORs.** Lit darkness against daylight 1.47 (1.34–1.60); unlit against daylight
  0.84 (0.68–1.04); unlit against lit 0.58 (0.46–0.72).
- **Urban roads.** At 30 mph, OR 1.37 (1.31–1.43) in daylight and 1.92 (1.74–2.13) in lit
  darkness, ratio 1.40 (1.26–1.57). At 20 mph, 1.81 (1.65–1.98) and 2.63 (2.14–3.23), ratio
  1.46 (1.16–1.83).

## Defects noticed

- **No beacon field.** The files say a crossing was a Zebra, not whether its globes were lit,
  working or present; Zebras exempt from globes are counted with the rest.
- **Converted codes.** For 2021–2023 the crossing field is converted from the older
  `pedestrian_crossing_physical_facilities_historic` field rather than collected under the
  2024 specification.
- **No exposure.** There is no count of pedestrians crossing in daylight or darkness, so the
  darkness share is the make-up of casualties, not a rate.
- **Few lit fast roads.** Lit darkness at 60 and 70 mph has 74 and 83 pedestrian casualties,
  so the lit rates that the unlit fast roads are set against are unstable.
- **Speed limit is not impact speed.** The limit is the road's, not the vehicle's speed at
  impact, and children may be hit by slower or reversing vehicles on the same road; the files
  record neither impact speed nor manoeuvre in this reading.
- **Severity is the police record.** The KSI split uses `casualty_severity`, not the adjusted
  severity columns.
- **Induced exposure is the reader's assumption.** The driver-age section treats drivers in
  multi-vehicle collisions without a pedestrian as a sample of drivers on the road, without
  filtering for fault; older drivers may drive at different hours and on different roads
  from those controls, and unlit roads carry few pedestrians.
