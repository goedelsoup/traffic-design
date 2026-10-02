---
name: "Department for Transport — road safety open data (STATS19), collision and casualty files 2021–2025, collisions at school crossing patrol sites"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025, coded with human crossing control by a school crossing patrol, against those coded at a Zebra crossing; casualties by class, pedestrian age, severity, hour, weekday and month."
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

## Defects noticed

- **Site, not duty.** The older field's labels run "None within 50 metres" to "Control by
  school crossing patrol", so the code seems to mark a patrol site near the collision, not a
  patrol on duty at the time. That reading is not stated in the guide.
- **Conversion and decline.** Code 11 collisions fell from 435 in 2023 to 257 in 2025 as the
  older field went missing, which may reflect recording rather than safety.
- **Code 11 hides the physical crossing.** A patrol at a Zebra or signalled crossing takes code
  11, not 13 or 14, in the new field.
- **No exposure.** No count of patrol sites, patrol hours or children crossing.
