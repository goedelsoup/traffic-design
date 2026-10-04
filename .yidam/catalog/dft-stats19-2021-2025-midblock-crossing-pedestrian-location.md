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
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-last-5-years.csv
    description: vehicle file, last 5 years, read for the striking vehicle's manoeuvre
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

## What the striking vehicle was doing

A later reading (2026-10-03) joined each pedestrian casualty to the vehicle that struck it,
by `collision_index` and the casualty row's `vehicle_reference`, and read that vehicle's
`vehicle_manoeuvre`: 19 "Going ahead", 5 "Moving off", 4 "Slowing or stopping", 1
"Reversing", 3 "Waiting to go ahead", 14 "Overtaking stationary vehicle on its offside",
99 "unknown (self reported)", -1 "Data missing or out of range". Overtaking pools 13, 14 and
15; turning pools 6, 7 and 9.

| Midblock, 2021–2025 | Light crossing: casualties | KSI | Zebra: casualties | KSI |
|---|---:|---:|---:|---:|
| All | 4,455 | 1,567 (35.2%) | 3,440 | 885 (25.7%) |
| Going ahead | 3,247 | 1,230 (37.9%) | 2,217 | 613 (27.6%) |
| Moving off | 340 | 99 (29.1%) | 230 | 71 (30.9%) |
| Slowing or stopping | 160 | 36 (22.5%) | 166 | 30 (18.1%) |
| Overtaking | 158 | 59 (37.3%) | 95 | 27 (28.4%) |
| Turning | 146 | 49 (33.6%) | 115 | 34 (29.6%) |
| Reversing | 125 | 23 (18.4%) | 120 | 35 (29.2%) |
| Unknown (99) | 92 | — | 301 | — |
| 30 mph, on the crossing, going ahead | 1,270 | 451 (35.5%) | 1,026 | 266 (25.9%) |

Killed while struck by a vehicle going ahead: 87 at light crossings and 28 at Zebras, of 100
and 30. Overtaking a stationary vehicle (code 14) struck 102 at light crossings and 52 at
Zebras.

## Severity, stratified by site and striking vehicle

A later reading (2026-10-04) added `first_road_class`, `urban_or_rural_area`,
`police_force`, `light_conditions`, `did_police_officer_attend_scene_of_accident`,
`age_of_casualty`, `casualty_injury_based` and the striking vehicle's `vehicle_type`.
The reader's Mantel–Haenszel odds ratios, light crossing against Zebra, midblock pedestrian
casualties (4,455 against 3,440), with Robins–Breslow–Greenland intervals. "London" is
police forces 1 and 48; "dark" is any `light_conditions` other than 1 (daylight); age bands
are under 16, 16–64, 65 and over and unknown. Striking vehicle groups: car (9), bus or
coach (10, 11), goods (19, 20, 21, 98), pedal cycle (1), other.

| Strata | Killed | KSI |
|---|---|---|
| None (crude) | 2.61 (1.73–3.93) | 1.57 (1.42–1.73) |
| Speed limit | 2.15 (1.42–3.27) | 1.48 (1.33–1.63) |
| Limit × road class × urban × London | 2.02 (1.29–3.18) | 1.41 (1.27–1.57) |
| Limit × road class × urban × force × dark × attended × age band | 1.90 (1.06–3.39) | 1.31 (1.14–1.50) |
| The same, urban replaced by injury-based reporting | 1.87 (1.05–3.34) | 1.29 (1.13–1.48) |
| The full strata × striking vehicle group | 2.22 (1.15–4.27) | 1.28 (1.10–1.50) |

Within the full strata (limit × road class × urban × force × dark × attended × age band):
struck by a vehicle going ahead (manoeuvre 18 or 19), KSI 1.39 (1.17–1.65); on the crossing
(`pedestrian_location` 1), KSI 1.25 (1.01–1.54) and killed 2.55 (0.93–6.99); struck by a car,
KSI 1.35 (1.14–1.60).

**Road class.** A roads: 2,582 of 4,455 at light crossings (58.0%), 1,038 of 3,440 at Zebras
(30.2%); unclassified 1,064 against 1,479. **Striking vehicle.** Car 3,145 against 2,677; bus
or coach (code 11) 236 (5.3%) against 88 (2.6%); van (19) 269 against 193.

## Defects

- **No exposure.** Nothing counts crossings, pedestrians using them, or vehicles passing. These
  are shares of casualties, not risks per crossing or per pedestrian. [verified]
- **Manoeuvre is not speed.** "Going ahead" covers a vehicle at any speed, and Zebras have
  more manoeuvres coded unknown, 301 against 92.
- **Signal state is not recorded.** Nothing says whether the pedestrian or the driver had a
  red. [verified]
- **The crossing field is converted.** For 2021–2023 it was "converted to the 2024 STATS19
  specification" from older fields. [verified] How cleanly the old codes map is not checked
  here. [open]
- **Midblock is a proxy.** "Not at junction or within 20 metres" excludes a light crossing set
  20 m or less from a side road. [verified]
- **Location is the officer's judgement.** "Elsewhere within 50m" does not say on which side
  or how far. [verified]
