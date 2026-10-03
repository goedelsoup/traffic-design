---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, pedestrian casualties by age, crossing masked by a parked or stationary vehicle"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, aged 0–4, 5–11, 12–15 and 25–59; the share crossing from behind a parked or stationary vehicle, the share crossing away from any facility, and killed or seriously injured among masked and unmasked crossers."
type: dataset
obtained: true
retrieved: 2026-10-03
ttl_days: 365
location:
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

Department for Transport, *Road safety open data*, the casualty file for the last 5 years;
the same release as
[pedestrian casualties by vehicle manoeuvre](dft-stats19-2021-2025-reversing-pedestrians.md),
whose scope statement ("personal injury collisions on public roads that are reported to the
police") applies here too.

## What was read

Every pedestrian casualty row (`casualty_class` 3): `age_of_casualty`,
`pedestrian_movement`, `pedestrian_location`, `casualty_severity` and
`casualty_adjusted_severity_serious`. Counts are this catalog's own tally.

Code labels, from the data guide, sheet `2024_code_list`: `pedestrian_movement` 1 "Crossing
from driver's nearside", 2 "Crossing from nearside - masked by parked or stationary
vehicle", 3 "Crossing from driver's offside", 4 "Crossing from offside - masked by  parked
or stationary vehicle" (double space in the guide), 9 "Unknown or other".
`pedestrian_location` 1 "Crossing on pedestrian crossing facility", 5 "In carriageway,
crossing elsewhere", 10 "Unknown or other". `casualty_severity` 1 "Fatal", 2 "Serious".

## Masked crossings, by age

Movement known means not 0, 9 or -1. Crossing means movement 1–4; masked means 2 or 4.

| Age | Casualties | Movement known | Crossing | Masked | Masked, of crossing |
|---|---:|---:|---:|---:|---:|
| 0–4 | 2,600 | 1,884 | 1,688 | 357 | 21.1% |
| 5–11 | 10,193 | 8,181 | 7,580 | 1,846 | 24.4% |
| 12–15 | 10,051 | 8,043 | 7,417 | 1,342 | 18.1% |
| 25–59 | 38,750 | 25,961 | 19,712 | 1,970 | 10.0% |

Location, of those with location known (codes 1–9): aged 5–11, 5,272 of 9,385 (56.2%)
crossing elsewhere in the carriageway and 1,449 (15.4%) on a crossing facility; aged 25–59,
11,437 of 34,734 (32.9%) and 6,372 (18.3%).

## Severity of crossers

Killed or seriously injured over crossers, and the share with the adjusted serious
probabilities added to deaths:

| Age | Masked: KSI / crossers | adjusted | Not masked: KSI / crossers | adjusted |
|---|---:|---:|---:|---:|
| 0–4 | 111 / 357 (31.1%) | 32.1% | 342 / 1,331 (25.7%) | 26.8% |
| 5–11 | 587 / 1,846 (31.8%) | 33.0% | 1,544 / 5,734 (26.9%) | 28.1% |
| 12–15 | 401 / 1,342 (29.9%) | 30.9% | 1,703 / 6,075 (28.0%) | 29.2% |
| 25–59 | 684 / 1,970 (34.7%) | 35.5% | 5,657 / 17,742 (31.9%) | 32.8% |

Deaths, masked against not masked: 0–4, 2 and 6; 5–11, 3 and 16; 12–15, 6 and 23; 25–59,
15 and 316. Crude odds ratio for KSI, masked against not, aged 5–11, by the reader: 1.27
(1.13–1.42); aged 25–59: 1.14.

## Defects noticed

- **No exposure.** These are casualty mixes, not risks per crossing; how often children
  cross from behind parked cars is not known.
- **Movement unknown for a fifth.** Code 0, 9 or missing for 2,012 of 10,193 aged 5–11.
- **Masking is the officer's coding.** It records a parked or stationary vehicle, not why
  the child crossed there or whether the child looked.
- **Severity recording changed.** Forces moved to injury-based reporting over these years;
  the adjusted column is DfT's correction for it.
