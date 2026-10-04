---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, e-scooter collisions by time"
description: "Police-recorded injury collisions in Great Britain, 2021–2025, involving a vehicle flagged as an e-scooter, by hour, day of the week and month, set beside collisions involving a pedal cycle: the shares in the bands of the Kelowna trip study, and the reader's odds ratios."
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

Department for Transport, *Road safety open data*, the collision and vehicle files for the
last 5 years; the same release as
[ridden horses](dft-stats19-2021-2025-ridden-horses.md), whose scope statement applies here too.

## What was read

Every vehicle row's `escooter_flag` and `vehicle_type`, and the collision's `time`,
`day_of_week` and `date`. Counts are this catalog's own tally.

Code labels, from the data guide: vehicle `escooter_flag` 1 "Vehicle was an e-scooter",
0 "Vehicle was not an e-scooter", "field introduced in 2023"; `vehicle_type` 1 "Pedal cycle";
`day_of_week` 1 Sunday, 7 Saturday.

## Counts

**Collisions: 6,744** with at least one vehicle flagged as an e-scooter; by year 1,352,
1,411, 1,292, 1,312 and 1,377 (2021–2025). The comparison group is the **79,524** collisions
with a pedal cycle and no flagged e-scooter. Every collision in both groups has a time.

**By band of the day**, using the bands of the
[Kelowna trip study](orvin-2021-kelowna-shared-e-scooter-demand.md):

| Band | E-scooter | Share | Pedal cycle | Share |
|---|---:|---:|---:|---:|
| Morning 06:00–10:00 | 876 | 13.0% | 17,401 | 21.9% |
| Mid-day 10:00–15:00 | 1,550 | 23.0% | 21,146 | 26.6% |
| Afternoon 15:00–19:00 | 2,532 | 37.5% | 26,568 | 33.4% |
| Evening 19:00–22:00 | 1,078 | 16.0% | 9,459 | 11.9% |
| Night 22:00–06:00 | 708 | 10.5% | 4,950 | 6.2% |

**By hour.** E-scooter collisions peak at 16:00–18:00 (10.0% and 10.2% of the day); the
08:00 hour holds 5.1%, against 9.0% for pedal cycles. Weekdays only, the 17:00 hour has 558
e-scooter collisions and the 08:00 hour 317; for pedal cycles 6,332 and 6,469.

**Weekends.** Saturday and Sunday hold 1,654 e-scooter collisions (24.5%) and 17,636 cycle
collisions (22.2%).

**By month**, e-scooter share: January 6.1%, February 6.2%, March 7.7%, April 8.3%, May 9.2%,
June 10.8%, July 10.8%, August 9.2%, September 9.5%, October 9.2%, November 7.3%, December 5.7%.
July and August together 1,348 (20.0%); pedal cycles 14,949 (18.8%).

**The reader's odds ratios** (Woolf intervals), e-scooter against pedal-cycle collisions, of
falling in the band: 19:00–06:00, 1.63 (1.54–1.72); 06:00–10:00, 0.53 (0.50–0.57); weekend,
1.14 (1.08–1.21); July–August, 1.08 (1.01–1.15).

## Defects noticed

- **Collisions, not trips.** No exposure is held; a band's share of collisions mixes how much
  riding happens then with how risky it is.
- **Shared and private scooters pooled.** The flag does not say whether the scooter was rented;
  outside the rental trials private e-scooters may not lawfully be used on roads, so their
  riding is undercounted in any trip data.
- **The flag predates its field.** The data guide gives the vehicle flag as introduced in 2023,
  yet the 2021 and 2022 rows carry it; how it was back-filled is not stated.
