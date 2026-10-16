---
name: "Department for Transport — road safety open data (STATS19), 1979 to latest year files, pedestrian severity and rear-end collisions in fog or mist, 1999–2025"
description: "Police-recorded injury collisions in Great Britain, 1999–2025, coded 'fog or mist' against 'fine no high winds'; the odds that a struck pedestrian died, and the share of two-vehicle collisions that were rear-end, each stratified by light, speed limit, urban or rural area and year."
type: dataset
obtained: true
retrieved: 2026-10-15
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-1979-latest-published-year.csv
    description: collision file, 1979 to latest published year, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-1979-latest-published-year.csv
    description: vehicle file, 1979 to latest published year, read for first point of impact
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-1979-latest-published-year.csv
    description: casualty file, 1979 to latest published year, read for pedestrian severity
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists), as read
---

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
from 1979 to the latest published year; the same download as
[pedestrians by sun and heading, 1999–2025](dft-stats19-1999-2025-pedestrians-low-sun.md).

## What was read

Collisions in 1999–2025 with `weather_conditions` 7 "Fog or mist" or 1 "Fine no high winds"
(code labels checked against the 2025 data guide), `light_conditions` 1 "Daylight",
4 "Darkness - lights lit", or 5 and 6 "Darkness - lights unlit" and "no lighting" taken
together, and `speed_limit` 20–70. Lighting unknown and missing values were dropped.
Pedestrians are casualties with `casualty_class` 3, with `casualty_severity`. A two-vehicle
collision (`number_of_vehicles` 2, two vehicle rows) is counted rear-end when one vehicle's
`first_point_of_impact` is 1 "Front" and the other's 2 "Back". Counts are this catalog's own
tally.

**Set before running:** the primary test is the odds that a struck pedestrian died, fog
against fine, Mantel–Haenszel over light × speed limit × urban or rural × year (Robins–
Breslow–Greenland interval). Secondary: killed or seriously injured (unadjusted severity),
the primary split by light, and the rear-end share of two-vehicle collisions by the same
strata, overall, by light and at 30, 40, 60 and 70 mph. The period and urban–rural splits were
added to the same run.

## Pedestrians struck

| Subset | Fog: killed / struck | Fine: killed / struck | Crude OR | Stratified OR (95% CI) |
|---|---|---|---|---|
| **All (primary)** | 87 / 1,859 (4.68%) | 9,911 / 562,135 (1.76%) | 2.74 | **0.90 (0.71–1.14)** |
| Daylight | 17 / 699 (2.43%) | 5,379 / 426,674 (1.26%) | 1.95 | 1.04 (0.64–1.70) |
| Dark, lit | 23 / 879 (2.62%) | 3,171 / 125,688 (2.52%) | 1.04 | 0.76 (0.49–1.17) |
| Dark, unlit or none | 47 / 281 (16.73%) | 1,361 / 9,773 (13.93%) | 1.24 | 0.94 (0.67–1.32) |
| Urban | 19 / 1,318 (1.44%) | 7,190 / 500,141 (1.44%) | 1.00 | 0.70 (0.44–1.10) |
| Rural | 67 / 539 (12.43%) | 2,721 / 61,984 (4.39%) | 3.09 | 1.00 (0.75–1.31) |
| 1999–2009 | 44 / 1,048 | 5,670 / 306,710 | 2.33 | 0.79 (0.57–1.09) |
| 2010–2025 | 43 / 811 | 4,241 / 255,425 | 3.32 | 1.05 (0.75–1.47) |

Killed or seriously injured: 554 / 1,859 (29.8%) in fog against 132,339 / 562,135 (23.5%),
crude 1.38, stratified 0.95 (0.86–1.05).

## Two-vehicle collisions, share rear-end

| Subset | Fog | Fine | Crude OR | Stratified OR (95% CI) |
|---|---|---|---|---|
| All | 3,503 / 11,069 (31.7%) | 590,548 / 1,986,018 (29.7%) | 1.09 | 1.08 (1.04–1.13) |
| Daylight | 2,013 / 6,010 | 478,305 / 1,570,037 | 1.15 | 1.08 (1.02–1.14) |
| Dark, lit | 971 / 3,142 | 93,664 / 347,756 | 1.21 | 1.11 (1.03–1.20) |
| Dark, unlit or none | 519 / 1,917 | 18,579 / 68,225 | 0.99 | 1.04 (0.93–1.16) |
| 30 mph | 1,265 / 4,594 (27.5%) | 355,879 / 1,291,529 (27.6%) | 1.00 | 1.03 (0.97–1.10) |
| 40 mph | 364 / 1,031 (35.3%) | 66,361 / 183,795 (36.1%) | 0.97 | 1.06 (0.93–1.21) |
| 60 mph | 864 / 3,513 (24.6%) | 68,939 / 274,720 (25.1%) | 0.97 | 1.05 (0.97–1.13) |
| 70 mph | 817 / 1,266 (64.5%) | 63,329 / 114,354 (55.4%) | 1.47 | 1.49 (1.33–1.68) |

## Defects noticed

- **"Fog or mist" is one code.** It does not give visibility; light mist and dense fog are
  pooled, and the officer records the weather at the time of the report.
- **Few fog cases.** 1,859 pedestrian casualties and 87 deaths in 27 years; fog is about 0.3%
  of the pedestrian casualties read.
- **Shares, not rates.** No traffic or walking counts by weather; these are severity given a
  crash and crash type given a two-vehicle crash, not crash risk.
- **Pile-ups excluded.** Only collisions with exactly two vehicles enter the rear-end share;
  chain collisions of three or more, which fog is known for, are left out.
- **Rear-end is inferred** from front and back impact points, not from a manoeuvre code.
