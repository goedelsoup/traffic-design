---
name: "Leeds City Council — Leeds city centre footfall data (hourly camera counts), May–September 2008–2026, against ERA5 daily maximum temperature at Leeds"
description: "Daily footfall at up to 16 Leeds city-centre counters on days at or above the 99th percentile of a 30-year climatology of daily maximum (25.8 °C), against ordinary days of the same month; a stratified rate ratio set before running, with a dose curve and the shift across the day."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://datamillnorth.org/dataset/leeds-city-centre-footfall-data
    description: "Data Mill North, Leeds City Council, \"Leeds city centre footfall data\"; the same 579 CSV files as the clock-change reading"
  - kind: url
    value: https://ckan.publishing.service.gov.uk/api/3/action/package_show?id=leeds-city-centre-footfall-data
    description: "the dataset's resource list as read from the government CKAN mirror, 582 resources (sha256 of the listing e2fea011…; of the 579 CSVs concatenated in name order 8d08e23f…)"
  - kind: url
    value: "https://archive-api.open-meteo.com/v1/archive?latitude=53.80&longitude=-1.55&start_date=1995-01-01&end_date=2026-07-31&daily=temperature_2m_max,precipitation_sum&timezone=Europe%2FLondon"
    description: "Open-Meteo archive, ERA5 reanalysis at the Leeds grid point; daily maximum 2 m temperature and precipitation by the local day, 1995 to July 2026 (sha256 1e901321…)"
---

Leeds City Council, *Leeds city centre footfall data*, open data on Data Mill North,
published under the Open Government Licence, read a fourth time. The
[clock-change reading](leeds-city-centre-footfall-2008-2025-clock-change.md) describes the
files and their layouts. Weather is ERA5 through Open-Meteo. The test repeats the
[Zürich](zurich-pedestrian-counts-2015-2025-hot-days.md) and
[Melbourne](melbourne-pedestrian-counting-system-hot-days.md) readings of hot days in a
British city.

## What was read

- **Counts.** Daily totals per counter, the sum of the hourly in and out counts. A day is
  complete with all 24 hours present and a total above zero. 2008–2019, every counter; from
  2022, only the 8 current counters, since five older names copy their profiles.
- **Weather.** ERA5 daily maximum 2 m temperature and precipitation for the local day, at
  the grid point nearest 53.80° N, 1.55° W.
- **Calendar.** English bank holidays from the Python `holidays` package.

## Set before running

Written before any count was set against the weather. The thresholds were computed from the
weather alone.

- **Exposure.** A hot day has a maximum at or above the 99th percentile of all daily maxima
  at the point in 1995–2024, which is 25.8 °C. Comparison days are in the same calendar
  month, below that month's 90th percentile in the same climatology: May 19.6, June 22.0,
  July 24.5, August 23.0, September 20.6 °C. Days in between are left out.
- **Units.** Counter-days, May–September, 2008 to July 2026, without 2020 and 2021 (lockdowns
  and reopening). Bank holidays count as Sundays.
- **Primary.** A Mantel–Haenszel rate ratio within strata of counter × year × month × day
  type (Monday–Friday, Saturday, Sunday or holiday). The 95% interval comes from a bootstrap
  over dates within year and month, 1,000 draws, percentile.
- **Checks.**
  1. Dry days only, with < 0.1 mm precipitation, on both sides.
  2. Strata by ISO week instead of month, to hold school holidays.
  3. A dose curve: maxima of 20–24.9, 25–29.9 and ≥ 30 °C against < 20 °C.
  4. The share of the day's walkers in 11:00–16:59 and in 19:00–22:59.
  5. Weekdays against weekends and holidays.
- **Expectation.** The British extreme is mild, as Zürich's is: 0.90–1.00.

## Primary result

63 hot dates, with maxima of 25.8–36.5 °C. 488 counter-days on them at 16 counters, against
3,264 comparison counter-days.

| Comparison | Rate ratio | 95% interval |
|---|---:|---:|
| **Walkers, hot (≥ 25.8 °C) against ordinary days of the month** | **0.972** | **0.947–0.996** |
| Dry days only | 0.932 | 0.896–0.968 |
| ISO-week strata | 0.986 | 0.952–1.019 |
| Weekdays | 0.977 | 0.952–1.002 |
| Weekends and holidays | 0.955 | 0.901–0.999 |

Checks used 400 bootstrap draws each.

**Dose curve, against days below 20 °C in the same stratum:**

| Daily maximum | Walkers |
|---|---:|
| 20–24.9 °C | 1.012 (1.003–1.022) |
| 25–29.9 °C | 0.988 (0.970–1.021) |
| ≥ 30 °C, 9 dates | 0.916 (0.833–0.995) |

**Across the day:** share of the day's walkers, hot days against comparison days of the same
stratum.

| Hours | Ratio of shares |
|---|---:|
| 11:00–16:59 | 0.962 |
| 19:00–22:59 | 1.111 |
| 06:00–09:59, added after the check was set | 1.053 |

Walking on the retail core fell by about 3% on a local 99th-percentile day, inside the range
expected and close to Zürich's 0.952. Against dry days it fell by about 7%. Below 30 °C it
barely changed. As in Zürich and Melbourne, walkers moved out of the middle of the day into
the morning and evening.

## Checks after the primary result

- **One date at a time.** Leaving out each hot date in turn gives 0.969–0.976. The single
  dates run from 0.702 to 1.195.
- **The hottest days.** 18 July 2022, 32.4 °C, gave 0.756, and 19 July 2022, 36.5 °C, the
  hottest day in the series, gave 0.702. The other seven dates at 30 °C and above gave
  0.909–1.073.

## Defects noticed

- **Shopping streets only.** The counters are on the retail core of one city, where many
  walkers are shoppers who can come another day. Residential and commuter walking is not
  counted.
- **A gridded maximum.** ERA5 smooths the hottest afternoons, so a station maximum was
  likely higher. The threshold and the dose bands are on the grid's own scale.
- **Few days of real heat.** Only 9 dates reached 30 °C, and only 3 reached 32 °C. The two
  that fell in July 2022 came under a national red warning, which is outside knowledge and
  not in the data; 26 June 2026, at 33.0 °C, gave 1.073.
- **Counters change between eras**, and 2017–2019 hold only some weeks.
