---
name: "Department for Transport STATS19 with ERA5 daily maximum gusts from the Open-Meteo archive — injury collisions and goods-vehicle overturns by gust speed, Great Britain 2005–2025"
description: "Injury collisions in Great Britain, 2005–2025, counted by day in 45 one-degree cells and set against each cell's daily maximum 10 m gust from ERA5 reanalysis; Mantel–Haenszel rate ratios by gust band within cell, year, month and weekend, with the primary contrast set before running."
type: dataset
obtained: true
retrieved: 2026-10-16
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-1979-latest-published-year.csv
    description: STATS19 collision file, 1979 to latest published year, read for date, position and weather
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-1979-latest-published-year.csv
    description: STATS19 vehicle file, read for vehicle type and overturning
  - kind: url
    value: https://archive-api.open-meteo.com/v1/archive
    description: "Open-Meteo historical weather API (ERA5 reanalysis), daily wind_gusts_10m_max and precipitation_sum at each cell centre, local day, CC BY 4.0"
---

Department for Transport, *Road safety open data*; Copernicus Climate Change Service ERA5
reanalysis as served by the Open-Meteo historical weather API.

## What was read

- **Collisions.** Every STATS19 injury collision from 2005 to 2025 with a recorded position,
  2,887,020 of them, in the 45 one-degree squares of latitude and longitude holding at least
  1,000 collisions (99.8% of those with a position).
- **Weather.** For each square, the daily maximum 10 m wind gust (km/h) and daily precipitation
  at its collision-weighted centre, 7,670 days, 345,150 square-days in all. One point stands
  for a square about 110 by 65 km.
- **Overturning.** A goods vehicle over 3.5 t is vehicle type 20, 21 or 98; overturned is
  skidding code 2, 4 or 5, as in
  [the 2021–2025 high-winds tally](dft-stats19-2021-2025-high-winds.md).
- Counts are this catalog's own tally.

**Set before running:** the rate per square-day of collisions in which a goods vehicle over
3.5 t overturned, on days with a gust of at least 80 km/h against days under 50 km/h, as a
Mantel–Haenszel rate ratio within square × year × month × weekend, with Greenland–Robins
confidence intervals. The band curve was to be read for where the ratio first clearly exceeds
1. Secondary: all injury collisions, with and without rain (≥1 mm) in the strata; goods
vehicle collisions without an overturn; car or van overturns; and the share the police coded
as high winds, as a check that the gust series tracks wind at the scene.

## Rate ratios by daily maximum gust, against under 50 km/h

| Gust, km/h | Square-days | Goods vehicle overturned | All injury collisions | Goods vehicle, no overturn | Car or van overturned | Police coded high winds |
|---|---:|---|---|---|---|---:|
| Under 50 | 231,786 | 1 (3,873) | 1 | 1 | 1 | 0.62% |
| 50–60 | 54,587 | 0.99 (0.91–1.07) | 0.99 (0.99–1.00) | 1.00 | 1.00 | 2.67% |
| 60–70 | 30,704 | 1.00 (0.90–1.11) | 0.99 (0.99–1.00) | 0.99 | 1.00 | 7.02% |
| 70–80 | 15,879 | 1.10 (0.95–1.28) | 0.98 (0.97–0.99) | 0.98 | 0.97 | 15.15% |
| 80–90 | 7,015 | 1.70 (1.39–2.09) | 0.99 (0.98–1.00) | 1.03 | 1.01 | 22.99% |
| 90 and over | 5,179 | 4.18 (3.42–5.12) | 0.96 (0.95–0.98) | 0.98 | 0.93 (0.87–0.98) | 36.29% |
| **80 and over (primary)** | 11,925 | **2.62 (2.25–3.04)**, 336 | 0.98 (0.97–0.99) | 1.02 (0.98–1.06) | 0.98 (0.94–1.02) | |

With rain in the strata, all injury collisions at 80 km/h and over gave 0.97 (0.96–0.98).

## Checks after the primary result

| Subset | Goods vehicle overturned, against under 50 km/h |
|---|---|
| 80–90 km/h | 1.70 (1.39–2.09), 126 |
| 90–100 km/h | 1.88 (1.41–2.52), 61 |
| 100 km/h and over | 9.48 (7.10–12.66), 149 |
| 80 and over, 2005–2014 | 2.80 (2.31–3.39), 228 |
| 80 and over, 2015–2025 | 2.32 (1.82–2.97), 108 |
| 80 and over, rain in strata | 2.14 (1.77–2.60) |
| 80 and over, squares at 55° N and north | 3.05 (2.17–4.29), 74 |
| 80 and over, squares south of 55° N | 2.52 (2.13–2.98), 262 |
| 80 and over, without 18 January 2007 | 2.34 (2.00–2.74), 298 |
| 80–100 km/h, without 18 January 2007 | 1.73 (1.45–2.06) |
| 100 and over, without 18 January 2007 | 7.90 (5.78–10.80), 111 |

The overturns at 100 km/h and over came on 41 days. One day, 18 January 2007 (Storm Kyrill),
held 38 of them, and the next were 8 January 2005 with 16 and 3 January 2012 with 11.

## Defects noticed

- **A reanalysis point is not the scene.** ERA5 is a grid of about 30 km, read at one point
  per square and as one daily maximum. Exposed bridges and embankments, where gusts run
  higher, are not resolved, so the gust at which overturning starts is a regional figure.
- **Days, not vehicle-miles.** The rate is per square-day. Goods vehicle collisions without an
  overturn did not change with gust, which suggests goods traffic did not fall much, but
  traffic is not measured.
- **A few storms carry the top band.** The 100 km/h-and-over figure rests on 41 days, one of
  which holds a quarter of its overturns.
- **The bands above 80 km/h were split after the primary result.**
