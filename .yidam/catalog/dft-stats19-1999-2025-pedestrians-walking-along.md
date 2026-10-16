---
name: "Department for Transport — road safety open data (STATS19), 1979 to latest year files, pedestrians struck walking along the carriageway facing or with their back to traffic, by light, 1999–2025"
description: "Police-recorded pedestrian casualties in Great Britain, 1999–2025, coded as walking along in the carriageway facing traffic or back to traffic; the odds of back to traffic in darkness without lighting and in lit darkness against daylight, within urban or rural area and speed limit; an out-of-sample replication on 1999–2020 of the 2021–2025 reading, with the primary comparison set before running."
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
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision and casualty files from 1979
to the latest published year. The method and codes are those of
[pedestrians walking along, 2021–2025](dft-stats19-2021-2025-pedestrians-walking-along.md),
applied by the reader's own code to every year from 1999.

## What was read

Casualties with `casualty_type` 0 "Pedestrian" and `pedestrian_movement` 7 "Walking along in
carriageway, facing traffic" or 8 "back to traffic", with `pedestrian_location` and
`casualty_severity`; joined by `collision_index` to `collision_year`, `light_conditions`,
`urban_or_rural_area` and `speed_limit`. Strata as in the 2021–2025 entry: urban or rural ×
speed limit 50 mph or more, or less. Counts are this catalog's own tally.

**Set before running:** the primary test is the odds that a casualty had their back to
traffic, `light_conditions` 6 "Darkness - no lighting" against 1 "Daylight", Mantel–Haenszel
over those strata (Robins–Breslow–Greenland interval), in 1999–2020, which do not overlap
the earlier reading; predicted above 1. Secondary: lit darkness (4) against daylight; year
added to the strata; casualties placed `pedestrian_location` 9 "In carriageway, not crossing"
only. The period splits were added to the same run.

## Check against the 2021–2025 entry

The full-history file gives the same counts for 2021–2025: no lighting 190 facing / 313 back,
daylight 1,991 / 1,863, lit 591 / 427; stratified 1.37 (1.10–1.70) and 0.83 (0.72–0.95).

## Back to traffic, by light

| Years | No lighting against daylight | Lit against daylight |
|---|---|---|
| **1999–2020 (primary)** | **1.43 (1.31–1.57)**; facing / back 1,154 / 2,743 against 6,211 / 9,865 | 0.81 (0.75–0.86); 2,055 / 2,609 |
| 1999–2020, year added | 1.42 (1.30–1.56) | 0.80 (0.75–0.86) |
| 1999–2009 | 1.47 (1.31–1.66) | 0.82 (0.75–0.89) |
| 2010–2020 | 1.37 (1.19–1.58) | 0.79 (0.70–0.88) |
| 1999–2020, in carriageway not crossing only | 1.59 (1.43–1.77) | 0.84 (0.77–0.91) |
| 1999–2025 | 1.44 (1.32–1.56) | 0.82 (0.77–0.87) |

Crude odds ratios for 1999–2020: 1.50 (1.39–1.61) and 0.80 (0.75–0.85).

## Facing and back to traffic by year

Casualties coded 7 / 8, and their share of all pedestrian casualties: 1999 704 / 1,191
(4.4%); 2004 631 / 968 (4.6%); 2009 324 / 621 (3.5%); 2014 345 / 517 (3.5%); 2019 342 / 461
(3.7%); 2020 331 / 417 (5.1%); 2021 476 / 456 (5.6%); 2023 590 / 580 (6.1%); 2025 739 / 581
(6.6%). Back-to-traffic casualties outnumbered facing ones in every year to 2020 and not after.

## Defects noticed

- **No exposure.** As in the 2021–2025 entry: no count of people walking in the road, or
  which way.
- **The light comparison assumes the same walking mix.** If walkers turn to face traffic more
  at night on unlit roads, the casualty mix moves towards facing, against the observed shift.
- **The mix changed from 2020.** Facing-traffic casualties rose from about 330 a year to 739 in
  2025, and both codes' share of pedestrian casualties rose; whether walking, coding or the
  CRASH reporting system lies behind this was not examined.
- **Location and movement disagree,** as in the 2021–2025 entry; restricting to "in
  carriageway, not crossing" strengthens rather than removes the result.
