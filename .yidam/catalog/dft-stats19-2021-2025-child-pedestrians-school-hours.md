---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, child pedestrians in the school-run hours"
description: "Police-recorded injury collisions in Great Britain, 2021–2025: pedestrians aged 5–15 hurt on weekdays outside August in the 08:00 and 15:00 clock hours, by single year of age, severity, and whether another child pedestrian was hurt in the same collision."
type: dataset
obtained: true
retrieved: 2026-10-04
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
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
for the last 5 years; the same release as
[mobility scooter riders](dft-stats19-2021-2025-mobility-scooter-riders.md), whose scope
statement ("personal injury collisions on public roads that are reported to the police")
applies here too.

## What was read

The collision's `date` ("DD/MM/YYYY"), `day_of_week` (2 "Monday" to 6 "Friday"), `time`
("HH:MM") and `pedestrian_crossing` (11 "Human crossing control by school crossing patrol");
every casualty row's `casualty_class` (3, pedestrian), `age_of_casualty` and
`casualty_severity`. Collisions on Monday to Friday, outside August, with `time` in the
08:00–08:59 or 15:00–15:59 hour; pedestrians aged 5 to 15. "With another child" means at
least one other pedestrian aged 5–15 was hurt in the same collision. Counts are this
catalog's own tally.

## Counts, 2021–2025

| | 08:00–08:59 | 15:00–15:59 |
|---|---:|---:|
| Child pedestrians hurt, 5–15 | 3,260 | 4,607 |
| Aged 5–10 | 928 (28.5%) | 1,471 (31.9%) |
| Aged 11–15 | 2,332 (71.5%) | 3,136 (68.1%) |
| With another child | 178 (5.5%) | 197 (4.3%) |
| With another child, aged 5–10 | 61 of 928 (6.6%) | 72 of 1,471 (4.9%) |
| With another child, aged 11–15 | 117 of 2,332 (5.0%) | 125 of 3,136 (4.0%) |
| Killed or seriously injured | 617 (18.9%) | 1,241 (26.9%) |
| At a school crossing patrol | 111 (48 aged 5–10; 8 with another child) | 134 (57; 6) |

Afternoon over morning: aged 5–10 ×1.59, aged 11–15 ×1.34. The reader's odds ratios,
afternoon against morning: hurt with another child 0.77 (0.63–0.95), and Mantel–Haenszel by
the two age bands 0.77 (0.62–0.94); aged 11–15 rather than 5–10, 0.85 (0.77–0.94).

By single year of age, morning / afternoon: 5: 132 / 215; 6: 122 / 191; 7: 112 / 173; 8: 103
/ 187; 9: 170 / 280; 10: 289 / 425; 11: 609 / 935; 12: 602 / 892; 13: 473 / 591; 14: 343 /
418; 15: 305 / 300.

## Defects noticed

- **No exposure.** Nothing counts children walking in each hour, so these are shares of
  casualties, not risks.
- **"With another child" is a weak proxy for walking in a group.** Children walking together
  are not always both hurt, and two children hurt together need not have been walking
  together. Adults with them are not identified as companions.
- **Clock hours, not school times.** School start and end times vary; the 08:00 and 15:00
  hours are a fixed window.
- **School holidays other than August are not removed.**
