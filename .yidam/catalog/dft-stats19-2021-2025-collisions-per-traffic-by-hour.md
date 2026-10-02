---
name: "Department for Transport — STATS19 collisions 2021–2025 by hour of the week, set against TRA0307 traffic indices"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025, counted by year, day of week and hour, divided among hours in proportion to each year's TRA0307 traffic index to give collisions per unit of motor traffic relative to the average hour; a derived tally."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: collision file, last 5 years, as read
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a0b7e78c510c3913d8267ce/tra0307-traffic-distribution-by-time-of-day.ods
    description: TRA0307 traffic indices, as read
---

A derived tally joining the [STATS19 collision file](dft-stats19-2021-2025-crossing-type-darkness.md)
to [TRA0307](dft-tra0307-traffic-by-time-of-day.md). Counts and ratios are by this catalog's
own arithmetic.

**Method.** Each collision is placed by `collision_year`, `day_of_week` (1 "Sunday" to 7
"Saturday") and the hour of `time`. For each year, the year's collisions are shared out over
the 168 hours of the week in proportion to that year's TRA0307 index; that is the expected
count if every unit of motor traffic carried the same risk. The ratio is observed over
expected, summed over 2021–2025. A ratio of 1 is the average.

| 2021–2025 | Collisions | Expected | Ratio | Killed or serious | Fatal | One vehicle | Share of 2025 traffic |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sat and Sun, 00:00–05:00 | 12,166 | 3,818 | 3.19 | 31.2% | 3.44% | 50.5% | 0.76% |
| Mon–Fri, 00:00–05:00 | 12,222 | 7,306 | 1.67 | 30.2% | 3.52% | 47.7% | 1.47% |
| Mon–Fri, 05:00–07:00 | 11,457 | 19,826 | 0.58 | 27.0% | 2.31% | 27.7% | 3.92% |
| Mon–Fri, 07:00–09:00 and 16:00–18:00 | 117,940 | 117,369 | 1.00 | 21.7% | 0.92% | 26.0% | 22.74% |
| All hours | 513,801 | 513,801 | 1.00 | 24.2% | 1.47% | 29.3% | 100% |

The highest single hour was Sunday 02:00–03:00, ratio 3.89; the lowest Tuesday 06:00–07:00,
0.55. Saturday ratios for 01:00, 02:00 and 03:00 were 3.61, 3.57 and 3.03; Sunday's 3.56, 3.89
and 3.80.

## Defects noticed

- **Different populations.** The traffic index counts motor vehicles; the collisions include
  pedestrians and cyclists, whose own hourly pattern is not in the index.
- **Flow, not distance.** The index measures flow past counting points, not vehicle-kilometres
  or time on the road.
- **Pandemic years.** TRA0307 flags 2020–2021 as affected; 2021 is included.
- **Day boundary.** Both sources use calendar days, so Saturday 01:00 is the night of Friday.
