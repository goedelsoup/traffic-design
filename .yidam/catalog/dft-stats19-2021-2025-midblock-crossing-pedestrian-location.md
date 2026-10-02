---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, pedestrian casualties at midblock light-controlled and Zebra crossings by where the pedestrian was"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, in collisions coded at a pedestrian light crossing or a Zebra crossing and not at or within 20 m of a junction; split by the pedestrian's recorded location (on the crossing, in the zig-zags, elsewhere within 50 m), movement, severity, age and speed limit."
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
[pedestrian casualties by crossing type and darkness](dft-stats19-2021-2025-crossing-type-darkness.md).

**What was read:** every collision row's `pedestrian_crossing`, `junction_detail`,
`speed_limit` and `light_conditions`; every pedestrian casualty row's `pedestrian_location`,
`pedestrian_movement`, `casualty_severity` and `age_of_casualty`. Pedestrians are casualty
class 3. Counts are by this catalog's own tally.

Code labels, from the data guide, sheet 1:
- `pedestrian_crossing` 13 "Zebra crossing"; 14 "Pedestrian light crossing (pelican or puffin
  or toucan or similar)". The guide marks this field "New field added with the 2024 data -
  data collected in or converted to the 2024 STATS19 specification".
- `junction_detail` 0 "Not at junction or within 20 metres". Here this is called midblock.
- `pedestrian_location` 1 "Crossing on pedestrian crossing facility"; 2 "Crossing in zig-zag
  approach lines"; 3 "Crossing in zig-zag exit lines"; 4 "Crossing elsewhere within 50m. of
  pedestrian crossing"; 5 "In carriageway, crossing elsewhere"; 6 "On footway or verge"; 10
  "Unknown or other".
- `pedestrian_movement` 2 "Crossing from nearside - masked by parked or stationary vehicle";
  4 "Crossing from offside - masked by  parked or stationary vehicle" (double space in the
  guide).

## Midblock pedestrian casualties, by where the pedestrian was

| | Light crossing (14) | Zebra (13) |
|---|---:|---:|
| Pedestrian casualties | 4,455 | 3,440 |
| On the crossing (1) | 2,176 (48.8%) | 2,084 (60.6%) |
| In the zig-zags (2, 3) | 110 (2.5%) | 97 (2.8%) |
| Elsewhere within 50 m (4) | 787 (17.7%) | 335 (9.7%) |
| In carriageway, crossing elsewhere (5) | 563 (12.6%) | 308 (9.0%) |
| On footway or verge (6) | 332 (7.5%) | 221 (6.4%) |
| Unknown or other (10) | 181 (4.1%) | 164 (4.8%) |
| Masked by a parked or stationary vehicle (movement 2, 4) | 393 (8.8%) | 171 (5.0%) |

The remaining rows are locations 7–9 and missing.

## Severity

Killed or seriously injured (KSI) is severity 1 or 2.

| | Light crossing | Zebra |
|---|---:|---:|
| All midblock: KSI | 1,567 (35.2%) | 885 (25.7%) |
| All midblock: killed | 100 | 30 |
| 30 mph roads only: KSI | 1,117 of 3,253 (34.3%) | 592 of 2,277 (26.0%) |
| 30 mph, on the crossing: KSI | 540 of 1,627 (33.2%) | 351 of 1,422 (24.7%) |
| Elsewhere within 50 m: KSI | 317 of 787 (40.3%) | 106 of 335 (31.6%) |

**Speed limits.** Light crossings: 20 mph 755, 30 mph 3,253, 40 mph 404, higher 43. Zebras:
20 mph 1,098, 30 mph 2,277, 40 mph 54, higher 11.

**Age, of known age.** Under 16: 1,221 of 4,379 (27.9%) at light crossings, against 766 of
3,369 (22.7%) at Zebras. 65 and over: 543 (12.4%) against 378 (11.2%).

**Movement of those hit on the crossing.** Light crossing: from the driver's nearside 1,160,
from the offside 680, masked 144, unknown 190. Zebra: 991, 742, 72 and 278.

## Defects

- **No exposure.** Nothing counts crossings, pedestrians using them, or vehicles passing. These
  are shares of casualties, not risks per crossing or per pedestrian. [verified]
- **Signal state is not recorded.** Nothing says whether the pedestrian or the driver had a
  red. [verified]
- **The crossing field is converted.** For 2021–2023 it was "converted to the 2024 STATS19
  specification" from older fields. [verified] How cleanly the old codes map is not checked
  here. [open]
- **Midblock is a proxy.** "Not at junction or within 20 metres" excludes a light crossing set
  20 m or less from a side road. [verified]
- **Location is the officer's judgement.** "Elsewhere within 50m" does not say on which side
  or how far. [verified]
