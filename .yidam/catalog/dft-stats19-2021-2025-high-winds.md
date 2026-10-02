---
name: "Department for Transport — road safety open data (STATS19), collision, vehicle and casualty files 2021–2025, crashes recorded in high winds"
description: "Police-recorded personal injury collisions on public roads in Great Britain, 2021–2025, split by the weather recorded at the scene; collisions in high winds (weather codes 4 and 5) against the same weather without high winds (codes 1 and 2), by severity, area, number of vehicles, vehicle overturning and casualty type."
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
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
for the last 5 years; the same release as
[pedestrians by vehicle type](dft-stats19-2021-2025-pedestrians-by-vehicle-type.md).

**What was read:** every collision row's `weather_conditions`, `collision_severity`,
`number_of_vehicles`, `urban_or_rural_area` and `speed_limit`; every vehicle row's
`vehicle_type` and `skidding_and_overturning`; every casualty row's `casualty_type`. Counts
are by this catalog's own tally.

Code labels, from the data guide, sheet 1: weather 1 "Fine no high winds", 2 "Raining no high
winds", 4 "Fine + high winds", 5 "Raining + high winds". Vehicle type 21 "Goods 7.5 tonnes mgw
and over"; 20 "Goods over 3.5t. and under 7.5t"; 98 "Goods vehicle - unknown weight".
Overturning is counted as skidding code 2 "Skidded and overturned", 4 "Jackknifed and
overturned" or 5 "Overturned".

- **Collisions by weather, 2021–2025:** code 1, 413,632; code 2, 55,834; code 4, 4,472;
  code 5, 5,173; code 8 "Other" 15,955; code 9 "Unknown" 14,566.
- **Fatal share of collisions:** fine 1.52%, fine with high winds 2.62%; raining 1.40%,
  raining with high winds 2.36%. Codes 1–2 pooled against 4–5 pooled, urban 0.83% against
  1.75% (313,753 and 5,415 collisions), rural 2.87% against 3.41% (155,660 and 4,228).
- **Single-vehicle share:** fine 28.3%, fine with high winds 36.2%; raining 33.1%, raining with
  high winds 42.8%. **Rural share:** 32.9%, 41.1%; 34.9%, 46.2%.
- **Vehicles overturned, share of vehicles involved:**

  | Vehicle | Fine | Fine + high winds | Raining | Raining + high winds |
  |---|---:|---:|---:|---:|
  | Pedal cycle | 8.37% | 8.04% | 8.15% | 8.89% |
  | Car | 3.19% | 4.50% | 4.11% | 6.23% |
  | Van, 3.5 t or under | 2.36% | 3.27% | 2.71% | 5.33% |
  | Goods over 3.5 t (20, 21, 98) | 3.46% (602 of 17,414) | 10.28% (22 of 214) | 3.34% (75 of 2,246) | 9.72% (28 of 288) |

  Goods 7.5 t and over alone, codes 1–2 pooled against 4–5: 532 of 12,368 (4.3%) against 45
  of 354 (12.7%). Goods over 3.5 t on 60 and 70 mph roads: 437 of 9,074 (4.8%) against 40 of
  295 (13.6%); on lower limits 240 of 10,586 (2.3%) against 10 of 207 (4.8%).
- **Casualty type, share of all casualties:** pedal cyclists, fine 12.4%, fine with high winds
  9.1%, raining 8.6%, raining with high winds 5.9%; pedestrians 14.3%, 15.1%, 13.9%, 13.8%.

## Defects noticed

- **No exposure.** The files hold no record of how many hours or vehicle-miles were driven in
  high winds, so the counts give the make-up of crashes in wind, not their rate.
- **Wind is an officer's judgement.** No wind speed is recorded; "high winds" is whatever the
  reporting officer coded.
- **Small cells.** The high-wind goods-vehicle overturns number 22 and 28.
- **Conversion sheet mislabels.** Sheet 2 of the data guide labels road-surface codes ("Dry",
  "Wet or damp", "Frost or ice") under `weather_conditions` in its historic column.
