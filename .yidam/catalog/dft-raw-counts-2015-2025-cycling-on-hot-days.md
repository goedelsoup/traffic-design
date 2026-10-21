---
name: "Department for Transport — road traffic raw manual counts, England 2015–2019 and 2022–2025, pedal cycles on hot summer days, with NASA POWER temperature"
description: "Daily pedal-cycle and motor-vehicle counts, 07:00–19:00, at DfT manual count points in England in May–September, on days at or above the local 95th percentile of daily maximum temperature against days below the 90th at the same count point; how much cycling rises on a hot British day, and how much of it comes from hot days being dry, set before running."
type: dataset
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: url
    value: "https://storage.googleapis.com/dft-statistics/road-traffic/downloads/data-gov-uk/dft_traffic_counts_raw_counts.zip"
    description: "DfT raw manual counts for Great Britain, one row per count point, direction, date and hour, dated June 2026 inside the archive (sha256 8b5ff900…)"
  - kind: url
    value: "https://power.larc.nasa.gov/api/temporal/daily/point?parameters=T2M_MAX,PRECTOTCORR&community=RE&longitude=-0.5&latitude=51.5&start=20150101&end=20251231&format=JSON"
    description: "NASA POWER daily point API, T2M_MAX and PRECTOTCORR (MERRA-2), requested at the count-weighted centre of each of 33 one-degree cells holding count points, local solar day (the 33 files concatenated in name order, sha256 c3beb9fb…)"
---

Department for Transport, *road traffic raw counts*, read against NASA POWER temperature.
[STATS19 on hot days](dft-stats19-2005-2025-extreme-heat-merra2.md) found 1.30 times the
cyclist casualties per area-day at the 99th percentile of daily maximum temperature, and read
it as more cycling. This reading counts the cycling. The groups, measure and test were written
before any count was read.

## What was read

- **Counts.** DfT manual counts in England, 2015–2019 and 2022–2025, May to September. Pedal
  cycles and all motor vehicles are summed over both directions for each count point and date.
  Only counts holding all twelve hours from 07:00 to 18:00 are kept: 45,918 counts at 20,328
  points, of which 9,753 points were counted more than once.
- **Weather.** NASA POWER daily maximum temperature and precipitation, MERRA-2 on a grid of
  about 50 km, at the count-weighted centre of each one-degree cell. Each count takes its
  cell's day.
- **Count dates.** Weekdays in term time only, by the
  [primary-schools reading](dft-raw-counts-2015-2025-cars-beside-primary-schools.md).

## Set before running

- **Hot and ordinary.** A hot day is at or above the cell's 95th percentile of May–September
  daily maximum, 2015–2025. An ordinary day is below its 90th. The 95th percentile ran from
  18.7 °C to 29.0 °C across cells. The STATS19 reading used the 99th, at which too few counts
  fall.
- **Estimator.** Strata are count points. Within each point holding both kinds of day, mean
  daily count on hot days against ordinary days, pooled with weights of hot × ordinary ÷ all
  counts. The 95% interval is by bootstrap over points, 1,000 draws for the primary and 400
  for the checks.
- **Checks.** Motor vehicles in the same strata. Dry days only on both sides, under 0.5 mm.
  Strata of point × month. Hot at the 99th percentile.
- **Reading rule.** An interval above 1 means cycling rises on hot days. A dry-only figure near
  1 beside a primary above it means the rise comes from hot days being dry, as in Zürich.
- **Expectation.** Cycles 1.10–1.30. Dry only 1.00–1.15. Motor vehicles 0.97–1.03.

## Primary result

| Hot day against ordinary day, same count point | Ratio | 95% interval | Points | Hot counts | Ordinary counts |
|---|---:|---:|---:|---:|---:|
| **Pedal cycles** | **1.178** | **1.115–1.258** | 1,014 | 1,062 | 2,872 |

| Check | Ratio | 95% interval | Points |
|---|---:|---:|---:|
| 1. Motor vehicles | 1.007 | 0.996–1.018 | 1,014 |
| 2. Pedal cycles, dry days on both sides | 1.057 | 1.006–1.113 | 670 |
| 2. Motor vehicles, dry days on both sides | 0.997 | 0.984–1.009 | 670 |
| 3. Pedal cycles, strata of point × month | 1.152 | 1.104–1.203 | 762 |
| 4. Pedal cycles, hot at the 99th percentile | 1.150 | 1.025–1.281 | 140 |

Every figure fell in its expected range. On a hot weekday a count point carried about 18% more
cycles than on an ordinary one, with motor traffic unchanged. Against dry days only the rise
was about 6%. So most of it comes from hot days being dry, and a little from the heat or the
season inside the month.

## Defects noticed

- **Different years.** A point's hot and ordinary counts usually fall in different years, so a
  trend in cycling over the decade enters each comparison. If hot days cluster in some summers,
  those years weigh more.
- **Weekday daytime only.** The counts hold no weekends, no evenings and no school holidays,
  and they stand on roads, not on paths. Leisure cycling on hot days is not counted.
- **A reanalysis cell is not a street.** MERRA-2 at about 50 km smooths urban heat, and the
  local solar day is not the clock day.
- **Single-day counts.** Each count is one day at one point, and only points counted on both
  kinds of day enter.
