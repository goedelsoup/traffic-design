---
name: "Department for Transport — road safety open data (STATS19), collision and casualty files 2021–2025, collisions at school crossing patrol sites"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025, coded with human crossing control by a school crossing patrol, against those coded at a Zebra crossing; casualties by class, pedestrian age, severity, hour, weekday and month."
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
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-last-5-years.csv
    description: vehicle file, last 5 years, as read (first point of impact, manoeuvre)
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision and casualty files for the
last 5 years; the same release as
[crossing type and darkness](dft-stats19-2021-2025-crossing-type-darkness.md).

**What was read:** every collision row's `pedestrian_crossing`,
`pedestrian_crossing_human_control_historic`, `number_of_vehicles`, `date`, `day_of_week` and
`time`; every casualty row's `casualty_class`, `casualty_severity` and `age_of_casualty`.
Counts are by this catalog's own tally.

Code labels, from the data guide: `pedestrian_crossing` 11 "Human crossing control by school
crossing patrol" and 13 "Zebra crossing" (sheet 1). Sheet 2 maps the older field's code 1
"Control by school crossing patrol" to 11, and its code 0 "None within 50 metres" to 0. Day of
week 1 "Sunday" to 7 "Saturday".

| 2021–2025 | Code 11, patrol | Code 13, Zebra |
|---|---:|---:|
| Collisions | 1,995 | 20,600 |
| Collisions with a pedestrian casualty | 772 | not tallied |
| Casualties: drivers or riders / passengers / pedestrians | 1,243 / 297 / 806 | 12,815 / 2,748 / 7,951 |
| Pedestrians killed or seriously injured | 196 (24.3%) | 1,991 (25.0%) |
| Pedestrians killed | 7 | 63 |
| Pedestrians aged 0–10 / 11–15 | 188 / 205 | 625 / 1,009 |
| Pedestrians aged 16–64 / 65 and over / age missing | 326 / 73 / 14 | 5,195 / 946 / 176 |
| Pedestrians hurt 07:00–09:59 / 15:00–17:59 / other hours | 274 / 324 / 208 | 1,377 / 2,380 / 4,194 |
| Pedestrians hurt on Sunday / Saturday | 31 / 38 | 602 / 886 |
| Pedestrians hurt in August | 18 | 431 |

Of the 1,223 code 11 collisions with no pedestrian casualty, 969 involved two vehicles and 152
one vehicle. By year, code 11 collisions numbered 438, 488 and 435 in 2021–2023, all with the
older field's code 1; 377 in 2024 (200 with code 1, 177 with it missing); 257 in 2025 (45 and
212).

**Quarter hours (read 2026-10-03).** The 806 pedestrian casualties by the quarter hour of
`time`, from the minutes already read. Recorded times heap on round minutes: 503 of 806 fall
on a multiple of five, 71 on :00 and 81 on :30. The second row of each pair keeps only the
303 casualties whose minute is not a multiple of five.

| Hour | :00–:14 | :15–:29 | :30–:44 | :45–:59 | Hour total |
|---|---:|---:|---:|---:|---:|
| 07:00 | 1 | 3 | 1 | 8 | 13 |
| 08:00 | 21 | 37 | 93 | 60 | 211 |
| 08:00, minute not a multiple of 5 | 8 | 12 | 34 | 18 | 72 |
| 09:00 | 29 | 11 | 2 | 8 | 50 |
| 14:00 | 7 | 10 | 4 | 18 | 39 |
| 15:00 | 63 | 76 | 68 | 26 | 233 |
| 15:00, minute not a multiple of 5 | 25 | 26 | 20 | 15 | 86 |
| 16:00 | 14 | 9 | 17 | 8 | 48 |
| 17:00 | 13 | 14 | 8 | 8 | 43 |

**Vehicle file (read 2026-10-03).** Each vehicle row's `first_point_of_impact` (1 "Front",
2 "Back", 3 "Offside", 4 "Nearside", 9 unknown, -1 missing) and `vehicle_manoeuvre` (3
"Waiting to go ahead", 4 "Slowing or stopping", 19 "Going ahead", 99 unknown), for the two-vehicle
collisions with no pedestrian casualty. A collision counts as front-to-back when one vehicle's
first point of impact is the front and the other's the back.

| Two vehicles, no pedestrian casualty | Code 11, patrol | Code 13, Zebra |
|---|---:|---:|
| Collisions | 969 | 10,976 |
| Front-to-back | 235 (24.3%) | 2,873 (26.2%) |
| Front-to-front | 190 | 1,653 |
| Front-to-offside / front-to-nearside | 127 / 110 | 1,453 / 1,447 |
| Either vehicle's impact point unknown or missing | 149 | 2,046 |
| Front-to-back share of those with both known | 235 of 820 (28.7%) | 2,873 of 8,930 (32.2%) |

In the 235 front-to-back collisions at patrol sites, the vehicle struck from behind was going
ahead in 58, unknown in 40, slowing or stopping in 38, waiting to go ahead in 37 and parked
in 26.

## Defects noticed

- **Site, not duty.** The older field's labels run "None within 50 metres" to "Control by
  school crossing patrol", so the code seems to mark a patrol site near the collision, not a
  patrol on duty at the time. That reading is not stated in the guide.
- **Conversion and decline.** Code 11 collisions fell from 435 in 2023 to 257 in 2025 as the
  older field went missing, which may reflect recording rather than safety.
- **Code 11 hides the physical crossing.** A patrol at a Zebra or signalled crossing takes code
  11, not 13 or 14, in the new field.
- **Rounded times.** Most times are rounded to five minutes, and the police record the time
  of the collision, which may be estimated after the fact.
- **No exposure.** No count of patrol sites, patrol hours or children crossing.
