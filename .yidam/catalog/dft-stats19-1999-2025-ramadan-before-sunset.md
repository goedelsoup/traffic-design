---
name: "Department for Transport — road safety open data (STATS19), 1979 to latest year files, pedestrian casualties in the 90 minutes before sunset during Ramadan, districts of England and Wales by Muslim share, 1999–2025"
description: "Police-recorded casualties in England and Wales, 1999–2025, in local authority districts where at least 20% of residents were Muslim at Census 2021 against districts under 2%; casualties in the 90 minutes before local sunset against daytime, in Ramadan against the four weeks either side; a triple ratio with the primary test set before running, and placebo months shifted by 60 to 180 days."
type: dataset
obtained: true
retrieved: 2026-10-15
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-1979-latest-published-year.csv
    description: collision file, 1979 to latest published year, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-1979-latest-published-year.csv
    description: casualty file, 1979 to latest published year, as read
  - kind: url
    value: https://www.nomisweb.co.uk/api/v01/dataset/NM_2049_1.data.csv?date=latest&geography=TYPE154&measures=20100
    description: "ONS Census 2021 table TS030 (religion) by local authority district, from Nomis, read for the Muslim share of usual residents"
  - kind: url
    value: https://pypi.org/project/hijridate/
    description: "hijridate, Umm al-Qura calendar conversion, read for the Gregorian dates of 1 Ramadan and 1 Shawwal, 1419–1447 AH"
---

Department for Transport, *Road safety open data*, the collision and casualty files from 1979
to the latest published year; Office for National Statistics, Census 2021 table TS030; and the
Umm al-Qura calendar as implemented in the `hijridate` Python package.

## What was read

Collisions in 1999–2025 with `local_authority_ons_district`, `date`, `time`, `latitude` and
`longitude`; casualties joined by `collision_index`, pedestrians being `casualty_type` 0.
Clock time was read as UK civil time. Sunrise and sunset were computed by the reader for each
collision's position and date, with the sun 0.833° below the horizon (NOAA low-precision
formula). Counts are this catalog's own tally.

The Muslim share of usual residents comes from Census 2021, category 6 "Muslim" over category 0
"Total: All usual residents", for 331 districts. Sixteen had 20% or more: Tower Hamlets
(39.9%), Blackburn with Darwen, Newham, Luton, Redbridge, Bradford, Birmingham, Slough,
Pendle, Oldham, Barking and Dagenham, Leicester, Manchester, Waltham Forest, Brent and
Westminster (20.0%). There were 193 districts under 2%. Ramadan in the Umm al-Qura calendar ran
from 1999-12-09 to 2000-01-07 at the start of the period and from 2025-03-01 to 2025-03-29 at
the end.

**Set before running:**

- **Days:** Ramadan, against the 28 days before it and 28 days starting the third day after it,
  so that Eid is skipped.
- **Windows:** "before sunset" is the 90 minutes up to local sunset; "day" runs from an hour
  after sunrise to 90 minutes before sunset.
- **Statistic:** in each group, the before-sunset count over the day count, in Ramadan over
  the comparison weeks; then the high-share districts over the low-share ones. The 95%
  interval comes from the eight Poisson counts.
- **Primary:** pedestrian casualties, predicted above 1. **Secondary:** all casualties; the
  three hours after sunset; the period halves.

## Results

| Outcome | High-share: Ramadan shift | Low-share: Ramadan shift | High over low |
|---|---|---|---|
| **Pedestrians, 90 min before sunset (primary)** | 1.10 (1.00–1.20) | 0.96 | **1.14 (1.02–1.27)** |
| All casualties, 90 min before sunset | 1.09 (1.05–1.14) | 1.00 | 1.10 (1.05–1.15) |
| Pedestrians, 3 h after sunset | 1.07 (0.99–1.15) | 1.02 | 1.05 (0.96–1.15) |
| All casualties, 3 h after sunset | 1.01 (0.98–1.04) | 1.01 | 1.00 (0.97–1.04) |
| Pedestrians before sunset, 1999–2012 | 1.13 (1.02–1.26) | 1.03 | 1.10 (0.97–1.25) |
| Pedestrians before sunset, 2013–2025 | 0.99 (0.83–1.18) | 0.82 | 1.21 (0.97–1.52) |

Pedestrian counts, high-share districts: Ramadan 900 before sunset and 4,444 by day; comparison
weeks 1,631 and 8,823. Low-share: 1,659 and 10,439; 3,231 and 19,600.

## Placebo months

Added after the primary result: the same pedestrian test with every Ramadan, and its comparison
weeks, moved by a fixed number of days. High over low: −120 days 1.04 (0.93–1.16); −90 0.97
(0.86–1.08); −60 1.06 (0.95–1.19); +60 0.94 (0.85–1.04); +90 1.04 (0.94–1.16); +120 1.00
(0.90–1.12); +180 0.99 (0.89–1.10). The true dates give the largest value, and the only one
whose interval excludes 1.

## Defects noticed

- **Areas, not people.** Religion is not in the crash records; a high-share district is still
  60–80% non-Muslim, so any effect on Muslims themselves is diluted by an unknown amount.
- **2021 shares applied to 1999.** Shares were lower in earlier decades; district codes that
  changed are dropped rather than mapped.
- **Unlike areas.** The high-share districts are urban and mostly in London and the north-west;
  the control districts are mostly rural. The comparison is within each group across weeks,
  but a seasonal pattern that differs by urban form would not cancel in any one year; it is
  spread across all seasons over the 27 years as Ramadan moves.
- **Calendar.** British mosques do not all follow Umm al-Qura; start dates may differ by a day
  or two.
- **No exposure.** No counts of walking or traffic by hour; a change in when trips are made
  and a change in risk per trip cannot be told apart.
