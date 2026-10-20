---
name: "Leeds City Council — Leeds city centre footfall data (hourly camera counts), November–March 2008–2026, against ERA5 snow depth at Leeds"
description: "Daily footfall at up to 16 Leeds city-centre counters on winter days with at least 1 cm of ERA5 snow lying at 07:00, against comparable days with none; the Zürich snow test repeated in a British city, set before running, with dry days, depth, cold days and fresh snowfall as checks."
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
    value: "https://archive-api.open-meteo.com/v1/archive?latitude=53.80&longitude=-1.55&start_date=2008-01-01&end_date=2026-07-31&hourly=snow_depth&daily=temperature_2m_mean,temperature_2m_min,precipitation_sum,snowfall_sum&timezone=Europe%2FLondon"
    description: "Open-Meteo archive, ERA5 reanalysis at the Leeds grid point; hourly snow depth and daily mean temperature, precipitation and snowfall by the local day, 2008 to July 2026 (sha256 df78a9c1…)"
---

Leeds City Council, *Leeds city centre footfall data*, open data on Data Mill North,
published under the Open Government Licence, read a sixth time. The
[clock-change reading](leeds-city-centre-footfall-2008-2025-clock-change.md) describes the
files. Weather is ERA5 through Open-Meteo, at the grid point the
[hot-days reading](leeds-city-centre-footfall-2008-2026-hot-days.md) used. The test repeats
the [Zürich snow reading](zurich-pedestrian-counts-2015-2025-snow-days.md).

## What was read

- **Counts.** Daily totals per counter, the sum of the hourly in and out counts. A day is
  complete with all 24 hours present and a total above zero. From 2020, only the 8 current
  counters, since five older names copy their profiles. Winters 2016/17 to 2019/20 have only
  some weeks of hourly data.
- **Snow.** ERA5 snow depth at 07:00 local time, at the grid point nearest 53.80° N,
  1.55° W, 49 m. It is a reanalysis value for a grid cell, not a measurement at a station.
- **Weather.** ERA5 daily mean temperature, precipitation and snowfall for the local day.
- **Calendar.** English bank holidays from the Python `holidays` package.

## Set before running

Written after the weather alone was read: 352 days from November to March, 2007/08–2025/26,
with at least 1 cm lying at 07:00, and 69 with 5 cm or more. Written before any count was set
against snow.

- **Units.** Counter-days, November–March, January 2008 to March 2026, complete days only.
  22 December–6 January is dropped as the holiday period. November 2020–July 2021 is dropped
  for the lockdowns and reopening. Bank holidays count as Sundays.
- **Exposure.** A snow day has ≥ 1 cm of ERA5 snow depth at 07:00, the threshold of the Zürich
  test. A no-snow day has below 0.1 cm.
- **Primary.** A Mantel–Haenszel rate ratio within strata of counter × year × month × day
  type (Monday–Friday, Saturday, Sunday or holiday). The 95% interval comes from a bootstrap
  over dates within year and month, 1,000 draws, percentile.
- **Checks.**
  1. Dry days only, with < 0.1 mm precipitation, on both sides.
  2. Depth: 1–4.9 cm and ≥ 5 cm.
  3. Against no-snow days with a mean of 2 °C or below.
  4. Fresh snow: ERA5 snowfall ≥ 1 cm that day or the day before, against no-snow days
     without it. This guards against a reanalysis that keeps snow lying too long.
  5. Weekdays against weekends and holidays.
  6. Complete counter-days on snow dates against no-snow dates.
- **Expectation.** 0.85–0.95, a larger fall than Zürich's 0.940 in a city less used to snow.

## Primary result

253 snow dates, with 1–21 cm lying, in 17 winters. 1,950 counter-days on them at 16 counters,
against 6,011 comparison counter-days.

| Comparison | Rate ratio | 95% interval | Snow dates |
|---|---:|---:|---:|
| **Walkers, ≥ 1 cm lying against none** | **0.949** | **0.927–0.971** | 253 |
| Dry days only | 0.980 | 0.944–1.012 | 92 |
| 1–4.9 cm | 0.957 | 0.935–0.983 | 192 |
| ≥ 5 cm | 0.920 | 0.864–0.963 | 61 |
| Against no-snow days ≤ 2 °C | 0.955 | 0.913–0.998 | 115 |
| Fresh snowfall ≥ 1 cm, that day or the day before | 0.908 | 0.875–0.939 | 137 |
| Weekdays | 0.954 | 0.930–0.977 | 170 |
| Weekends and holidays | 0.938 | 0.898–0.978 | 83 |

Checks used 400 bootstrap draws each.

Walking on the retail core fell by about 5% on a day with snow lying, near Zürich's 6% and at
the mild end of the range expected. The fall grew with depth and with fresh snow, and held
against cold days without snow. Unlike Zürich's, it did not hold on dry days: with no
precipitation on either side, the interval includes 1.

## Checks after the primary result

- **Completeness cannot be read.** Check 6 gave 1.000 on both sides. Absent days are absent
  from the files rather than present with gaps, so a drop in recording on snow days could not
  be told from a drop in walking. The check does not do what it was set to do.
- **One winter at a time.** Added after the primary result. Leaving out each winter gives
  0.946–0.954. Winter 2012/13, with 53 snow dates, gives 0.947 when left out.

## Defects noticed

- **A grid cell, not a station.** ERA5 snow depth is modelled for a cell about 30 km across.
  It may keep snow lying after streets have cleared, which would pull the ratio towards 1.
  The fresh-snow check, at 0.908, fits that.
- **Lying snow, not footway condition.** Gritting, clearance and ice are not in the data.
- **Shopping streets only.** Many walkers here are shoppers who can come another day.
  Residential and commuter walking is not counted.
- **Counters change between eras**, and 2016/17–2019/20 hold only some weeks.
