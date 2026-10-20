---
name: "City of Melbourne — Pedestrian Counting System (counts per hour), every sensor, 20 October 2024 to 19 October 2026, against ERA5 daily maximum temperature at the CBD"
description: "Daily pedestrian totals at every sensor on days at or above the 99th percentile of a 30-year climatology of daily maximum (36.4 °C), against ordinary days of the same month; a stratified rate ratio set before running, with a dose curve and the shift across the day."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: "https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-monthly-counts-per-hour/exports/csv?select=location_id,sensing_date,hourday,pedestriancount"
    description: "CSV export as downloaded, the whole window the portal held; 1,626,831 rows, 102 locations, 20 October 2024 to 19 October 2026 (sha256 b8c1c126…)"
  - kind: url
    value: "https://archive-api.open-meteo.com/v1/archive?latitude=-37.81&longitude=144.96&start_date=1995-01-01&end_date=2026-10-15&daily=temperature_2m_max,precipitation_sum&timezone=Australia%2FMelbourne"
    description: "Open-Meteo archive, ERA5 reanalysis at the CBD grid point; daily maximum 2 m temperature and precipitation by the local day, 1995 to 15 October 2026 (sha256 1d7dab6b…)"
---

City of Melbourne, *Pedestrian Counting System (counts per hour)*, open dataset published
on data.melbourne.vic.gov.au, read here a fifth time; the
[2025 extract](melbourne-pedestrian-counting-system-2025.md) describes the sensors. The
portal keeps a rolling window of about two years, so this extract holds two summers and an
earlier one cannot be added. Weather is ERA5 through Open-Meteo, since no station series was
read. The test follows the
[Zürich reading of hot days](zurich-pedestrian-counts-2015-2025-hot-days.md), with a
threshold from a long climatology because the counts hold only two summers.

## What was read

- **Counts.** Daily totals per sensor, the sum of the hourly counts. A day is complete with
  all 24 hours present and a total above zero.
- **Weather.** ERA5 daily maximum 2 m temperature and precipitation for the local day, at
  −37.81, 144.96.
- **Calendar.** Victorian public holidays from the Python `holidays` package.

## Set before running

Written before any count was compared:

- **Exposure.** A hot day has a maximum at or above the 99th percentile of all daily maxima
  at the point in 1995–2024, which is 36.4 °C. Comparison days are in the same calendar
  month, with a maximum below that month's 90th percentile in the same climatology. Days in
  between are left out.
- **Units.** Pedestrian sensor-days. Public holidays count as Sundays, and 24 December to
  6 January is dropped.
- **Primary.** A Mantel–Haenszel rate ratio within strata of sensor × year × month × day type
  (Monday–Friday, Saturday, Sunday or holiday). The 95% interval comes from a bootstrap over
  dates within year and month, 1,000 draws, percentile.
- **Checks.**
  1. Dry days only, with < 0.1 mm precipitation, on both sides.
  2. Strata by ISO week instead of month, to hold school holidays.
  3. A dose curve: maxima of 25–29.9, 30–34.9, 35–39.9 and ≥ 40 °C against < 25 °C.
  4. The share of the day's pedestrians in 11:00–16:59 and in 19:00–22:59.
- **Expectation.** Walking falls more than Zürich's 0.95, to 0.75–0.95.

## Primary result

12 hot dates, with maxima of 36.8–43.4 °C; 7 of them weekdays. 819 complete pedestrian
sensor-days on them, at 98 sensors, against 39,098 comparison sensor-days.

| Comparison | Rate ratio | 95% interval |
|---|---:|---:|
| **Pedestrians, hot (≥ 36.4 °C) against ordinary days of the month** | **0.781** | **0.699–0.845** |
| Pedestrians, dry days only | 0.771 | 0.660–0.853 |
| Pedestrians, ISO-week strata | 0.753 | 0.667–0.879 |

Checks used 400 bootstrap draws each.

**Dose curve, against days below 25 °C in the same stratum:**

| Daily maximum | Pedestrians |
|---|---:|
| 25–29.9 °C | 1.019 (0.990–1.051) |
| 30–34.9 °C | 0.982 (0.951–1.015) |
| 35–39.9 °C | 0.959 (0.903–1.010) |
| ≥ 40 °C | 0.658 (0.617–0.685) |

**Across the day:** share of the day's pedestrians, hot days against comparison days of the
same months and sensors.

| Hours | Ratio of shares |
|---|---:|
| 11:00–16:59 | 0.905 |
| 19:00–22:59 | 1.114 |
| 06:00–09:59, added after the check was set | 1.074 |

Walking fell by about a fifth on days at the local 99th percentile, at the bottom of the
range expected. Against dry days it was the same, so here rain does not hide the effect.
Below 35 °C walking barely changed. At 40 °C and above it fell by about a third. As in
Zürich, walkers moved out of the middle of the day into the morning and evening.

## Checks after the primary result

- **One date at a time.** Leaving out each hot date in turn gives 0.758–0.794. The single
  dates run from 0.631 to 1.017. The six at 40 °C and above give 0.631–0.810, and the
  mildest, 15 March 2025 at 37.2 °C, gives 1.017.
- **Weekdays against weekends.** 0.733 on the 7 weekday hot dates; 0.862 on the 5 weekend
  and holiday ones.
- **Missing night hours as zero.** Of 71,488 sensor-days, 48,868 hold all 24 hours, and the
  missing hours are almost all 23:00–05:00, which suggests that hours with no count are left
  out. Counting a missing hour as zero, with 07:00–18:59 required, keeps 66,597 days at 102
  sensors and gives 0.775 (0.702–0.855).

## Defects noticed

- **Two summers.** Twelve hot dates in two summers, and the portal's rolling window keeps no
  earlier ones. The interval is over dates and is wide for that reason.
- **A gridded maximum.** ERA5 at about 25 km smooths the city's hottest afternoons, so a
  station maximum on these days was likely higher. The threshold and the dose bands are on
  the grid's own scale.
- **Hot days are January's.** Eight of the twelve fall in January and early February, in the
  school holidays and the tennis season. The ISO-week strata hold the first and give the same
  answer; the second is not tested.
- **Sensors sit in the central city.** The counters are on central-city streets, where many walkers are commuters and visitors who can stay away. Suburban
  walking is not counted.
