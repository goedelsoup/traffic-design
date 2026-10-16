---
name: "Department for Transport STATS19 with NASA POWER (MERRA-2) daily maximum temperature — pedestrian and cyclist casualties and their severity on each square's hottest days, Great Britain 2005–2025"
description: "Pedestrian and cyclist casualties in Great Britain, 2005–2025, in 45 one-degree squares, on days at or above each square's 99th percentile of daily maximum temperature against days below its 90th; Mantel–Haenszel odds of killed or seriously injured and rate ratios per square-day, within square, year and month, with the primary test set before running."
type: dataset
obtained: true
retrieved: 2026-10-16
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-1979-latest-published-year.csv
    description: STATS19 collision file, read for date, position, urban or rural and speed limit
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-1979-latest-published-year.csv
    description: STATS19 casualty file, read for casualty type, severity and age
  - kind: url
    value: https://power.larc.nasa.gov/api/temporal/daily/point
    description: "NASA POWER daily point API, T2M_MAX and T2M (MERRA-2), at each square's collision-weighted centre, local solar day"
  - kind: url
    value: https://archive-api.open-meteo.com/v1/archive
    description: "Open-Meteo historical weather API (ERA5), daily temperature_2m_max, for 15 of the squares only, used as a check"
---

Department for Transport, *Road safety open data*; NASA Langley Research Center, POWER
project, daily data from the MERRA-2 reanalysis.

## What was read

- **Casualties.** Every STATS19 pedestrian (`casualty_type` 0) and cyclist (1) casualty in a
  collision with a recorded position, 2005–2025, 863,191 in all, placed in the 45 one-degree
  squares used in [the wind and gust tally](dft-stats19-2005-2025-wind-gusts-era5.md).
- **Temperature.** For each square, the daily maximum 2 m temperature at its
  collision-weighted centre from NASA POWER (MERRA-2, a grid of about 50 km), by local solar
  day. A square's 99th percentile ran from 18.9 °C to 28.5 °C, its 90th from 15.8 °C to
  23.1 °C. The coolest squares are coastal and northern.
- **Source change before running.** The plan was to use Open-Meteo's ERA5 series, as for wind.
  Its daily request limit stopped the download after 15 of 45 squares, so all 45 were taken
  from NASA POWER instead, before any result was seen.
- Counts are this catalog's own tally.

**Set before running:** a hot day is at or above the square's 99th percentile of daily
maximum temperature, and a reference day is below its 90th. Among pedestrian casualties, the
primary test was the odds of being killed or seriously injured on a hot day against a
reference day. It was a Mantel–Haenszel odds ratio within square × year × month × urban or
rural × speed limit (30 mph and under against higher), with Robins–Breslow–Greenland CI.
Because it is conditional on being struck, it does not depend on how many people walk.
Secondary: the same for cyclists and for pedestrians aged 70 and over, and casualty counts per
square-day as Mantel–Haenszel rate ratios within square × year × month × weekend.

## Results, hot day against reference day

| Measure | Pedestrians | Cyclists |
|---|---|---|
| **Odds of killed or seriously injured (primary for pedestrians)** | **1.02 (0.94–1.11)**, 1,058 of 4,073 hot-day casualties KSI | 1.09 (1.00–1.19), 1,114 of 4,831 |
| Same, pedestrians aged 70 and over | 1.10 (0.82–1.46), 125 of 305 | |
| Casualties per square-day | 1.07 (1.03–1.11), 4,300 on 3,411 hot square-days | 1.30 (1.26–1.35), 5,143 |
| Killed or seriously injured per square-day | 1.10 (1.03–1.18), 1,148 | |

## Checks after the primary result

| Check | Result |
|---|---|
| Daily mean temperature instead of maximum, pedestrian KSI odds | 1.06 (0.97–1.16) |
| Same, cyclist KSI odds | 1.03 (0.94–1.13) |
| Same, pedestrians per square-day | 1.03 (0.99–1.07) |
| Same, cyclists per square-day | 1.25 (1.21–1.30) |
| Same, pedestrian KSI per square-day | 1.10 (1.02–1.18) |
| ERA5 daily maximum, 15 squares only, pedestrian KSI odds | 1.02 (0.93–1.11) |
| Same, pedestrians per square-day | 1.09 (1.05–1.13) |

## Defects noticed

- **Mild heat.** A British 99th-percentile day is far cooler than a Californian one, so this
  tests local extremes, not heat of the same absolute size.
- **The reference is the same month, not the minimum-risk temperature.** Hot days are set
  against cooler days of the same month in the same square, so season is held. The comparison
  is narrower than Hsu et al.'s.
- **No exposure.** Counts per day mix risk with how many walk and cycle, which likely rises
  in warm, dry weather.
- **Severity recording changed** as forces moved to injury-based reporting from about 2016.
  Holding year and square equal absorbs a change between years, not a change within a month.
- **A reanalysis point is not a street.** MERRA-2 is about 50 km across and smooths urban heat.
