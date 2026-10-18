---
name: "City of Zürich — automatic pedestrian and cycle counts (quarter-hour values), 2015–2025, against daily maximum temperature at MeteoSwiss Zürich/Fluntern"
description: "Daily pedestrian and cycle totals at the city's automatic counters on days at or above the 99th percentile of daily maximum temperature, against ordinary days of the same month; a stratified rate ratio set before running, with a dose curve and the shift across the day."
type: dataset
obtained: true
retrieved: 2026-10-16
ttl_days: 365
location:
  - kind: url
    value: https://data.stadt-zuerich.ch/dataset/ted_taz_verkehrszaehlungen_werte_fussgaenger_velo
    description: "Stadt Zürich open data, \"Daten der automatischen Fussgänger- und Velozählung – Viertelstundenwerte\"; the yearly CSVs for 2015–2025 were read"
  - kind: url
    value: https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/sma/ogd-smn_sma_d_historical.csv
    description: "MeteoSwiss open data, automatic network, Zürich/Fluntern daily values; tre200dx, maximum temperature 2 m above ground, and rka150d0, precipitation (sha256 8a74cb18…)"
  - kind: url
    value: https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/sma/ogd-smn_sma_d_recent.csv
    description: "the same station's recent file, read for overlap; it adds no day before 2026"
---

Stadt Zürich, Tiefbauamt, *Daten der automatischen Fussgänger- und Velozählung –
Viertelstundenwerte*, open data. MeteoSwiss, open station data for Zürich/Fluntern (station
SMA, 556 m). These are the downloads of 16 October 2026 made for the
[snow reading](zurich-pedestrian-counts-2015-2025-snow-days.md), read again on 18 October
2026 for heat.

## What was read

- **Counts.** Daily totals per counter, for pedestrians (FUSS_IN plus FUSS_OUT) and
  bicycles. A day is complete with 92, 96 or 100 quarter-hours with a value and a total
  above zero. For the time-of-day check, hourly totals were read on the hot and comparison
  days of the months that had a hot day.
- **Weather.** tre200dx, the daily maximum, and rka150d0, precipitation 0–0 UTC.

## Set before running

Written before any count was compared:

- **Exposure.** A hot day has a maximum at or above the 99th percentile of all daily maxima
  at Fluntern in 2015–2025, which is 32.7 °C. Comparison days are in the same calendar month,
  with a maximum below that month's 90th percentile. Days in between are left out. This
  follows the corpus's
  [British heat test](dft-stats19-2005-2025-extreme-heat-merra2.md).
- **Units.** Pedestrian counter-days. Public holidays count as Sundays, and 24 December to
  6 January is dropped.
- **Primary.** A Mantel–Haenszel rate ratio within strata of counter × year × month × day
  type (Monday–Friday, Saturday, Sunday or holiday). The 95% interval comes from a bootstrap
  over dates within year and month, 1,000 draws, percentile.
- **Checks.**
  1. Bicycles.
  2. Dry days only, with < 0.1 mm precipitation, on both sides.
  3. Strata by ISO week instead of month, to hold school holidays.
  4. A dose curve: maxima of 25–27.9, 28–30.9 and ≥ 31 °C against < 25 °C.
  5. The share of the day's pedestrians in 11:00–16:59 and in 19:00–22:59.
- **Expectation.** Walking falls somewhat, 0.85–1.00. Cycling unclear.

## Primary result

42 hot dates. 584 pedestrian counter-days and 892 cycle counter-days on them.

| Comparison | Rate ratio | 95% interval |
|---|---:|---:|
| **Pedestrians, hot (≥ 32.7 °C) against ordinary days of the month** | **0.952** | **0.908–0.998** |
| Bicycles, same | 1.153 | 1.090–1.224 |
| Pedestrians, dry days only | 0.905 | 0.867–0.946 |
| Bicycles, dry days only | 1.010 | 0.965–1.059 |
| Pedestrians, ISO-week strata (28 hot dates) | 0.970 | 0.923–1.017 |
| Bicycles, ISO-week strata | 1.091 | 1.044–1.144 |

Checks used 400 bootstrap draws each.

**Dose curve, against days below 25 °C in the same stratum:**

| Daily maximum | Pedestrians | Bicycles |
|---|---:|---:|
| 25–27.9 °C | 1.108 (1.087–1.130) | 1.245 (1.214–1.274) |
| 28–30.9 °C | 1.103 (1.070–1.133) | 1.278 (1.233–1.318) |
| ≥ 31 °C | 1.041 (0.999–1.074) | 1.314 (1.245–1.366) |

**Across the day:** share of the day's pedestrians, hot days against comparison days.

| Hours | Ratio of shares |
|---|---:|
| 11:00–16:59 | 0.905 (0.890–0.928) |
| 19:00–22:59 | 1.059 (1.021–1.090) |
| 06:00–09:59, added after the check was set | 1.097 (1.061–1.131) |

Walking fell by about a twentieth on the hottest days. Against dry ordinary days it fell by
a tenth. Cycling rose by about a sixth, but against dry days it did not change. So the rise
in cycling comes from hot days being dry. Walking rose on warm days and fell back toward the
level of cooler days only at 31 °C and above. On hot days walkers moved out of the middle of
the day, into the morning and late evening.

## Checks after the primary result

- **Weekdays against weekends.** 0.963 (0.929–1.000) Monday to Friday, on 30 hot dates.
  0.918 (0.769–1.063) at weekends, on 12.
- **The ISO-week strata** keep only the 28 hot dates that share a week with a comparison day.
  They put walking at 0.970, with an interval that reaches 1.

## Defects noticed

- **One station on a hill.** Fluntern, at 556 m, runs cooler than the city floor. The
  threshold of 32.7 °C there is a hotter day in the streets.
- **A mild extreme.** Zürich's 99th percentile is far below a Californian one. The curve
  above ends where much hotter places begin.
- **Midday shift, daily totals.** The fall at midday is larger than the daily fall. At
  11:00–16:59, walking on hot days was about 0.95 × 0.905 ≈ 0.86 of an ordinary day, an
  inference from two estimates rather than one.
- **The comparison days include rain.** Against dry days only, the effect of heat on walking
  is larger and on cycling vanishes.
- **Where counters sit.** They are mostly on cycle routes, bridges and central streets. The
  lakeside, where people walk for leisure on hot days, may not be counted. The counter list
  was not read.
