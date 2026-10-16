---
name: "City of Zürich — automatic pedestrian and cycle counts (quarter-hour values), 2015–2025, against lying snow at MeteoSwiss Zürich/Fluntern"
description: "Daily pedestrian and cycle totals at the city's automatic counters in the winter months of 2015–2025, compared on days with and without at least 1 cm of lying snow; a stratified rate ratio set before running."
type: dataset
obtained: true
retrieved: 2026-10-16
ttl_days: 365
location:
  - kind: url
    value: https://data.stadt-zuerich.ch/dataset/ted_taz_verkehrszaehlungen_werte_fussgaenger_velo
    description: "Stadt Zürich open data, \"Daten der automatischen Fussgänger- und Velozählung – Viertelstundenwerte\"; the yearly CSVs for 2015–2025 were read"
  - kind: url
    value: https://data.geo.admin.ch/ch.meteoschweiz.ogd-nime/sma/ogd-nime_sma_d_historical.csv
    description: "MeteoSwiss open data, manual precipitation network, Zürich/Fluntern daily values; hto000d0, lying snow at the morning reading (sha256 ec8cdd2f…)"
  - kind: url
    value: https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/sma/ogd-smn_sma_d_historical.csv
    description: "MeteoSwiss open data, automatic network, Zürich/Fluntern daily values; rka150d0, precipitation 0–0 UTC, and tre200d0, mean temperature (sha256 8a74cb18…)"
---

Stadt Zürich, Tiefbauamt, *Daten der automatischen Fussgänger- und Velozählung –
Viertelstundenwerte*, open data. MeteoSwiss, open station data for Zürich/Fluntern (station SMA,
556 m). All three were downloaded on 16 October 2026 and analysed locally.

## What was read

- **Counts.** One row per counter per quarter-hour, with FK_STANDORT (counter), DATUM, and
  FUSS_IN, FUSS_OUT, VELO_IN and VELO_OUT. They were summed by counter, mode and date. A day
  was kept when it had 92, 96 or 100 quarter-hours with a value, which allows for the clock
  changes, and a total above zero.
- **Snow.** hto000d0, "lying snow at the morning reading", from the manual network. The
  automatic network's snow depth (htoautd0) starts only in mid-2024, so the manual series
  was used.
- **Weather.** rka150d0, precipitation 0–0 UTC, and tre200d0, mean temperature, from the
  automatic network.

## Set before running

Written before any snow against no-snow comparison was made:

- **Units.** Pedestrian counter-days, November to March, 2015–2025, complete days only. 22
  December to 6 January is dropped as the holiday period. Good Friday and Easter Monday count
  as Sundays.
- **Exposure.** A snow day has ≥ 1 cm lying at Fluntern that morning, the threshold Hippi &
  Kangas used. A no-snow day has 0 cm.
- **Primary.** A Mantel–Haenszel rate ratio of daily pedestrians, snow days against no-snow
  days, within strata of counter × calendar month × day type (Monday–Friday, Saturday, Sunday
  or holiday). Days are the denominator. The 95% interval comes from a bootstrap over dates,
  resampling within each calendar month, 1,000 draws, percentile. Snow lies across the whole
  city, so the date is the unit of independence.
- **Checks.**
  1. Bicycles, by the same design, expected to fall more.
  2. Dry days only, with < 0.1 mm precipitation, on both sides.
  3. Depth: 1–4 cm and ≥ 5 cm.
  4. A cold comparator: no-snow days at ≤ 2 °C mean.

## Primary result

64 pedestrian counters, 18,070 counter-days, 244 snow dates and 1,199 no-snow dates. Lying
snow reached 40 cm at most.

| Comparison | Rate ratio | 95% interval | Snow counter-days | Snow dates |
|---|---:|---:|---:|---:|
| **Pedestrians, ≥ 1 cm against none** | **0.940** | **0.918–0.965** | 2,655 | 244 |
| Bicycles, same | 0.752 | 0.719–0.791 | 4,468 | 244 |
| Pedestrians, dry days only | 0.926 | 0.889–0.975 | 772 | 105 |
| Bicycles, dry days only | 0.747 | 0.699–0.818 | 1,474 | 105 |
| Pedestrians, 1–4 cm | 0.960 | 0.937–0.989 | 1,643 | 143 |
| Pedestrians, ≥ 5 cm | 0.914 | 0.869–0.956 | 1,012 | 101 |
| Pedestrians, against no-snow days ≤ 2 °C | 0.957 | 0.929–0.991 | 2,273 | 244 |

Checks 1–4 used 400 bootstrap draws each.

Walking at these counters was about 6% lower on a day with snow lying than on a comparable day
without. Cycling fell by a quarter, so the snow measure separates the days. The drop held on
dry days, rose with depth, and shrank only slightly against cold days without snow.

## Checks after the primary result

- **Counters do not fail in snow.** 99.3% of pedestrian counter-days on snow dates were
  complete, against 98.7% on no-snow dates. So the ratio is not a drop in recording.
- **Across counters.** Of 49 counters with at least 10 snow days, 46 had a ratio below 1:
  median 0.934, interquartile range 0.867–0.978.
- **By day type.** Monday–Friday 0.945, Saturday 0.932, Sunday or holiday 0.905. The fall is
  larger on days without commuting.

## Defects noticed

- **One station for the whole city.** Fluntern is at 556 m, above most of the city, so it may
  record snow on days when lower streets are clear. That would pull the ratio toward 1.
- **Lying snow, not footway condition.** The data say nothing on cleared or icy footways.
- **Where counters sit.** They are on streets, paths and bridges the city chose to count,
  mostly central and along cycle routes. The counter list was not read.
- **The ratio is in counts past a counter, not trips or kilometres.** People on foot in snow
  may also walk shorter routes, which a count past a point does not show.
