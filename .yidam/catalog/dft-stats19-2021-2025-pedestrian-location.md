---
name: "Department for Transport — road safety open data (STATS19), collision, vehicle and casualty files 2021–2025, pedestrian casualties by pedestrian location"
description: "Police-recorded personal injury collisions on public roads in Great Britain, 2021–2025; pedestrian casualties counted by where the pedestrian was (on a crossing facility, within 50 m of one, crossing elsewhere, on the footway), with fatal shares by speed limit and junction detail."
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
    description: open dataset data guide 2025 (code lists and conversion sheet), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
for the last 5 years: the same release and join as
[pedestrians by vehicle type](dft-stats19-2021-2025-pedestrians-by-vehicle-type.md), grouped
here by the casualty's `pedestrian_location`.

## What was read

Every row of the three files; the 2024 code list and the 2011-to-2024 conversion sheet of the
2025 data guide.

- **Codes, data guide.** `pedestrian_location` 1 = "Crossing on pedestrian crossing
  facility"; 4 = "Crossing elsewhere within 50m. of pedestrian crossing"; 5 = "In
  carriageway, crossing elsewhere"; 6 = "On footway or verge"; 9 = "In carriageway, not
  crossing"; 10 = "Unknown or other". `junction_detail` 0 = "Not at junction or within 20
  metres". `vehicle_manoeuvre` 19 = "Going ahead". `speed_limit`: "20,30,40,50,60,70 are the
  only valid speed limits on public highways".
- **Counts by the reader, all 94,398 pedestrian casualties 2021–2025.**

  | pedestrian location | casualties | share | fatal | fatal share |
  |---|---:|---:|---:|---:|
  | 1 on crossing facility | 15,540 | 16.5% | 225 | 1.45% |
  | 4 elsewhere within 50 m of crossing | 5,473 | 5.8% | 122 | 2.23% |
  | 5 crossing elsewhere | 34,401 | 36.4% | 630 | 1.83% |
  | 6 footway or verge | 12,235 | 13.0% | 193 | 1.58% |
  | 9 in carriageway, not crossing | 9,708 | 10.3% | 323 | 3.33% |
  | 10 unknown or other | 9,190 | 9.7% | 191 | 2.08% |

  Codes 2, 3, 7, 8 and −1 hold the remaining 7,851.
- **Code 5 by speed limit, casualties (fatal, fatal share).** 20 mph 8,203 (66, 0.80%);
  30 mph 24,358 (352, 1.45%); 40 mph 1,136 (71, 6.25%); 50 mph 205 (32, 15.61%); 60 mph 365
  (60, 16.44%); 70 mph 134 (49, 36.57%).
- **Code 1 by speed limit.** 20 mph 4,413 (35, 0.79%); 30 mph 10,124 (143, 1.41%); 40 mph 871
  (44, 5.05%).
- **Code 4 by speed limit.** 20 mph 1,560 (24, 1.54%); 30 mph 3,690 (80, 2.17%); 40 mph 191
  (14, 7.33%).
- **Code 5, other splits.** Urban 30,759. Struck by a vehicle going ahead 19,652. Junction
  detail known for 33,869, of which 16,098 (47.5%) were coded not at or within 20 m of a
  junction; by year 49.6%, 48.6%, 47.7%, 45.9% and 46.1%, 2021 to 2025.
- **Codes 1, 4 and 5 at 30 mph, stratified** (a later reading). Fatal / casualties, fatal
  share. Further codes from the data guide: `pedestrian_movement` 1 "Crossing from driver's
  nearside", 2 "Crossing from nearside - masked by parked or stationary vehicle", 3
  "Crossing from driver's offside", 4 "Crossing from offside - masked by parked or
  stationary vehicle"; `light_conditions` 1 "Daylight", 4–7 darkness; `first_road_class` 1
  "Motorway", 2 "A(M)", 3 "A", 4 "B", 5 "C", 6 "Unclassified"; `vehicle_type` 8 and 9 taxi
  and car, from the striking vehicle's row. Age from `age_of_casualty`.

  | 30 mph | 1 on crossing | 4 within 50 m | 5 elsewhere |
  |---|---|---|---|
  | All | 143/10,124, 1.41% | 80/3,690, 2.17% | 352/24,358, 1.45% |
  | Aged 0–69 | 73/9,040, 0.81% | 50/3,146, 1.59% | 169/20,812, 0.81% |
  | Aged 70+ | 70/929, 7.53% | 30/474, 6.33% | 183/2,965, 6.17% |
  | Daylight | 75/7,024, 1.07% | 41/2,461, 1.67% | 191/17,685, 1.08% |
  | Darkness | 68/3,100, 2.19% | 39/1,228, 3.18% | 161/6,673, 2.41% |
  | Struck by car or taxi | 89/8,193, 1.09% | 51/3,005, 1.70% | 240/20,647, 1.16% |
  | Masked (movement 2, 4) | 4/530, 0.75% | 6/536, 1.12% | 26/3,453, 0.75% |
  | Not masked (movement 1, 3) | 132/8,520, 1.55% | 68/2,897, 2.35% | 279/18,060, 1.54% |
  | Motorway, A(M) or A road | 81/5,004, 1.62% | 42/1,792, 2.34% | 142/6,315, 2.25% |
  | B, C or unclassified | 62/5,120, 1.21% | 38/1,898, 2.00% | 210/18,043, 1.16% |
  | Not at or within 20 m of a junction | 54/4,242, 1.27% | 35/1,441, 2.43% | 183/11,446, 1.60% |
  | At a junction | 88/5,596, 1.57% | 45/2,193, 2.05% | 163/12,608, 1.29% |

## Killed or seriously injured, and police attendance, aged 0–69 at 30 mph

A later reading took the same pedestrians aged 0–69 at 30 mph and added `casualty_severity`
(1 "Fatal", 2 "Serious"; killed or seriously injured, KSI, is 1 or 2) and the collision's
`did_police_officer_attend_scene_of_accident`: 1 "Yes"; 2 "No"; 3 "No - accident was reported
using a self completion  form (self rep only)" (data guide, sheet 1; double space in the
guide). `police_force` 1 "Metropolitan Police".

| Aged 0–69, 30 mph | 1 on crossing | 4 within 50 m | 5 elsewhere |
|---|---|---|---|
| All: KSI / casualties (killed) | 2,546/9,040, 28.2% (73) | 1,083/3,146, 34.4% (50) | 6,304/20,812, 30.3% (169) |
| Officer attended (1) | 2,032/5,743 (71 killed) | 917/2,431 (50 killed) | 5,040/14,136 (163 killed) |
| Not attended (2) | 251/1,466 | 88/392 | 799/3,938 |
| Self-reported (3) | 263/1,831 | 78/323 | 465/2,738 |

An officer attended for 77% of the band's casualties against 64% of those on a crossing.
Every death within 50 m was in an attended collision.

The reader computed odds ratios, code 4 against the others, Woolf intervals for crude ones and
Mantel–Haenszel with Robins–Breslow–Greenland 95% intervals over the three attendance codes:
- KSI, crude: against code 1 1.34 (1.23–1.46); against code 5 1.21 (1.12–1.31).
- KSI, by attendance: against code 1 1.19 (1.09–1.30); against code 5 1.13 (1.04–1.22).
- Killed, crude: against code 1 1.98 (1.38–2.85); against code 5 1.97 (1.44–2.71).
- Killed, by attendance: against code 1 1.64 (1.14–2.36); against code 5 1.76 (1.28–2.42).
- Attended only, against code 1: KSI 1.11 (1.00–1.22); killed 1.68 (1.16–2.42).

KSI share, code 4 against code 1, by other splits: Metropolitan Police 28.4% against 23.3%,
other forces 35.8% against 29.7%; 2021–2023 33.4% against 28.0%, 2024–2025 36.2% against
28.5%. At 20 mph, all ages: 439/1,338 (32.8%) against 969/3,970 (24.4%), odds ratio 1.51
(1.32–1.73).

## Manoeuvre, movement, light and junction, aged 0–69 at 30 mph

A later reading joined the same 32,998 pedestrians to the striking vehicle's
`vehicle_manoeuvre`, grouped by the reader: 19 "Going ahead"; 6, 7, 9 turning (U-turn,
left, right); 1–5, 8, 10, 20 slow or standing (reversing, parked, waiting, slowing or
stopping, moving off, parking); 11–15 changing lane or overtaking; 99 and −1 kept as an
unknown stratum. `pedestrian_movement` 2, 4, 6 are the codes "masked by parked or
stationary vehicle"; 3, 4 cross from the driver's offside. Light is code 1 against the
rest; junction is `junction_detail` other than 0.

| Aged 0–69, 30 mph | 1 on crossing | 4 within 50 m | 5 elsewhere |
|---|---|---|---|
| Casualties | 9,040 | 3,146 | 20,812 |
| Going ahead | 64.4% | 61.3% | 60.7% |
| Turning | 9.8% | 15.5% | 16.6% |
| Slow or standing | 13.7% | 15.1% | 13.7% |
| Changing lane or overtaking | 2.1% | 5.1% | 4.0% |
| Manoeuvre unknown | 10.0% | 3.1% | 4.9% |
| Masked | 5.4% | 15.7% | 15.3% |
| From the offside | 35.2% | 38.0% | 33.4% |
| At a junction | 57.6% | 59.9% | 51.4% |
| Dark | 31.6% | 35.3% | 28.1% |

Mantel–Haenszel odds ratios, code 4 against code 1, stratified by attendance and then by
the added fields:

| Strata | KSI | Killed |
|---|---|---|
| Attendance | 1.19 (1.09–1.30) | 1.64 (1.14–2.36) |
| × manoeuvre | 1.16 (1.06–1.27) | 1.65 (1.14–2.39) |
| × manoeuvre × movement | 1.16 (1.06–1.28) | 1.80 (1.24–2.62) |
| × manoeuvre × light × junction | 1.15 (1.05–1.26) | 1.56 (1.08–2.27) |

- **Subsets, by attendance.** Going ahead only: KSI 1.13 (1.01–1.26), killed 1.47
  (0.98–2.22). Going ahead and crossing from the nearside unmasked (movement 1): KSI 1.17
  (1.01–1.37).
- **Against code 5.** Attendance × manoeuvre × light × junction: KSI 1.08 (0.99–1.17),
  killed 1.51 (1.09–2.10). Going ahead only, by attendance: KSI 1.05 (0.95–1.16), killed
  1.66 (1.15–2.40).

## Defects noticed

- **Roundabouts were folded into "not at junction".** The conversion sheet maps the historic
  `junction_detail` codes 1 "Roundabout", 2 "Mini-roundabout" and 5 "Slip road" to the new
  code 0 "Not at or within 20 metres of junction". So for years converted from the old
  specification, code 0 includes roundabouts and slip roads. The small fall in the code-0
  share after 2023 fits that, but the files do not say which years were converted.
- **Location is the police officer's coding.** Whether a casualty "crossing elsewhere" was
  crossing midblock or across a junction arm is given only by the junction field, with the
  defect above.
- **No exposure.** The files hold no count of crossings by location, so a share of casualties
  is not a risk per crossing.
- **Speed limit is not impact speed.** It is the posted limit at the collision site.
