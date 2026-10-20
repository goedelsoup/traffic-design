---
name: "Seattle Department of Transportation — bicycle and pedestrian counters (hourly), five counters with pedestrian counts, 2013–2026, against ERA5 daily maximum temperature"
description: "Daily pedestrian totals at four trail counters and one overpass in Seattle on days at or above the 99th percentile of a 30-year climatology of daily maximum (30.2 °C on the ERA5 grid), against ordinary days of the same month; the Melbourne test repeated, set before running, with counter faults found and removed afterwards."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: "https://data.seattle.gov/api/views/2z5v-ecg8/rows.csv?accessType=DOWNLOAD"
    description: "Burke-Gilman Trail north of NE 70th St, hourly; data 2014 to October 2020 used (sha256 ce603459…)"
  - kind: url
    value: "https://data.seattle.gov/api/views/u38e-ybnc/rows.csv?accessType=DOWNLOAD"
    description: "Mountain to Sound Trail west of the I-90 bridge, hourly, December 2013 to September 2026 (sha256 5c6995a2…)"
  - kind: url
    value: "https://data.seattle.gov/api/views/4qej-qvrz/rows.csv?accessType=DOWNLOAD"
    description: "Elliott Bay Trail in Myrtle Edwards Park, hourly, December 2013 to December 2025 (sha256 e4c72202…)"
  - kind: url
    value: "https://data.seattle.gov/api/views/uh8h-bme7/rows.csv?accessType=DOWNLOAD"
    description: "Chief Sealth Trail north of Thistle, hourly, out of service since 2021; data 2014–2015 used (sha256 679ce4c2…)"
  - kind: url
    value: "https://data.seattle.gov/api/views/t8i6-tipf/rows.csv?accessType=DOWNLOAD"
    description: "Thomas St Overpass, hourly, May 2025 to August 2026 (sha256 5e0a3bfd…)"
  - kind: url
    value: "https://archive-api.open-meteo.com/v1/archive?latitude=47.61&longitude=-122.33&start_date=1995-01-01&end_date=2026-10-15&daily=temperature_2m_max,precipitation_sum&timezone=America%2FLos_Angeles"
    description: "Open-Meteo archive, ERA5 reanalysis at the grid point 47.63, −122.32; daily maximum 2 m temperature and precipitation by the local day, 1995 to 15 October 2026 (sha256 7ac481ea…)"
---

Seattle Department of Transportation, bicycle and pedestrian counter datasets on
data.seattle.gov, read here for the first time. Each is an hourly series by direction, with
pedestrians and cyclists counted apart. Only the five counters that count pedestrians were
used. The test repeats the
[Melbourne reading of hot days](melbourne-pedestrian-counting-system-hot-days.md), which
follows the [Zürich one](zurich-pedestrian-counts-2015-2025-hot-days.md). Weather is ERA5
through Open-Meteo, as there.

## What was read

- **Counts.** Daily pedestrian totals per counter, the sum of both directions' hourly
  counts. A day is complete with all 24 hours present in both pedestrian columns and a total
  above zero. 10,412 counter-days were complete.
- **Weather.** ERA5 daily maximum 2 m temperature and precipitation for the local day.
- **Calendar.** United States and Washington holidays from the Python `holidays` package.

## Set before running

Written before any count was compared:

- **Exposure.** A hot day has a maximum at or above the 99th percentile of all daily maxima
  at the point in 1995–2024, which is 30.2 °C. Comparison days are in the same calendar
  month, with a maximum below that month's 90th percentile in the same climatology, for
  example 28.9 °C in July. Days in between are left out.
- **Units.** Pedestrian counter-days. Holidays count as Sundays, and 24 December to 6 January
  is dropped.
- **Primary.** A Mantel–Haenszel rate ratio within strata of counter × year × month × day
  type (Monday–Friday, Saturday, Sunday or holiday). The 95% interval comes from a bootstrap
  over dates within year and month, 1,000 draws, percentile.
- **Checks** (400 draws each).
  1. Dry days only, with < 0.1 mm precipitation, on both sides.
  2. Strata by ISO week instead of month.
  3. A dose curve: maxima of 25–29.9, 30–34.9, 35–39.9 and ≥ 40 °C against < 25 °C.
  4. The share of the day's pedestrians in 11:00–16:59 and in 19:00–22:59.
  5. The heat dome of 26–28 June 2021 alone.
- **Expectation.** 0.80–0.97. The counters are on trails, where much walking is for leisure,
  in a city with little air conditioning.

## Primary result

58 hot dates, with maxima of 30.2–37.9 °C; 38 of them weekdays; 24 in July, 18 in August, 13
in June and 3 in September. 153 complete hot counter-days at the five counters, against 8,666
comparison counter-days.

| Comparison | Rate ratio | 95% interval |
|---|---:|---:|
| **Pedestrians, hot (≥ 30.2 °C) against ordinary days of the month** | **1.155** | **0.939–1.404** |
| Pedestrians, dry days only | 1.109 | 0.890–1.372 |
| Pedestrians, ISO-week strata | 1.144 | 0.898–1.443 |

**Dose curve, against days below 25 °C in the same stratum:**

| Daily maximum | Dates | Pedestrians |
|---|---:|---:|
| 25–29.9 °C | 363 | 1.020 (0.971–1.090) |
| 30–34.9 °C | 60 | 1.153 (0.934–1.434) |
| 35–39.9 °C | 2 | 0.626 (no interval) |
| ≥ 40 °C | 0 | — |

**Heat dome, 26–28 June 2021:** 0.642. Only the Elliott Bay counter was complete on those
days, and most bootstrap draws held no hot date, so no interval can be given.

**Across the day:** the share of the day's pedestrians in 11:00–16:59 was 0.908 of the
comparison days' share, and in 19:00–22:59 1.152.

By the rule set before running, walking did not fall on Seattle's hot days: the interval
holds 1, and the estimate is above the expected range. As in Zürich and Melbourne, walkers
moved out of the middle of the day into the evening.

## Checks after the primary result

Added after the primary result, because one counter's ratio was 2.7. They were not set
before running.

- **Counter faults.** Some days are far outside what a trail carries: the Burke-Gilman counter
  recorded 19,016 pedestrians on 5 September 2017, against a monthly median of 338, and
  4,360 on 19 August 2016. Dropping counter-days above four times or below a quarter of their
  counter's median for that month removes 228 of 10,412 counter-days, 13 of them hot. Then:

  | Comparison | Rate ratio | 95% interval |
  |---|---:|---:|
  | Pedestrians, faults removed | 1.032 | 0.932–1.164 |
  | Dry days only, faults removed | 0.983 | 0.877–1.107 |

  By counter, faults removed: Burke-Gilman 0.890, Mountain to Sound 0.922, Elliott Bay
  1.047, Thomas St 1.006, Chief Sealth 1.679 on 14 hot days. Dose bands, faults removed:
  25–29.9 °C 1.088, 30–31.9 °C 1.046, 32–34.9 °C 1.107, 35–39.9 °C 0.626.
- **The days at 35 °C and above, one at a time,** against the same comparison days:
  16 August 2020 at 36.1 °C, 0.737 at two counters; 26 June 2021 at 34.6 °C, 0.731;
  27 June at 34.4 °C, 0.719; 28 June at 37.9 °C, 0.502; 29 June at 32.7 °C, 0.894, each at
  Elliott Bay only.
- **Weekdays against weekends,** before faults were removed: 1.194 and 1.069.

## Defects noticed

- **Counter faults.** The series hold spikes and drop-outs that the portal does not flag. The
  pre-set primary was run with them, and the cleaning rule was chosen after seeing them.
- **Few counters, rarely together.** The five series overlap little. From 2021 to 2022 only
  Elliott Bay was complete, so the heat dome rests on one counter.
- **Trails, not streets.** Four of the five counters stand on multi-use trails, where walking
  is often leisure. Only the Thomas St Overpass, in 2025–2026, is on a city route.
- **A gridded maximum, and a mild threshold.** ERA5 at about 25 km smooths the hottest
  afternoons. On this grid Seattle's 99th percentile is 30.2 °C, below Melbourne's 36.4 °C,
  and only two dates reached 35 °C.
- **Wildfire smoke** fell on some late-summer comparison days, which would lower them and
  pull the ratio up. It is not in the data.
- **Seattle is not California.** It is a United States city that drives more than central
  Melbourne, but its climate is mild and its summers dry.
