---
name: "City of Melbourne — Pedestrian Counting System (counts per hour), Bourke Street Mall North and South, October–December 2024"
description: "Hourly pedestrian counts at the two Bourke Street Mall sensors from the start of the dataset on 2 October 2024 to 31 December 2024, summarised locally into a mid-October to November baseline, the fortnight before Christmas, Christmas Day, Boxing Day and the days after."
type: dataset
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: "https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-monthly-counts-per-hour/exports/csv?select=location_id,sensing_date,hourday,pedestriancount&where=location_id in (1,2) and sensing_date>=date'2024-01-01' and sensing_date<date'2025-01-01'"
    description: CSV export as downloaded (query parameters URL-encoded in the request); 4,366 data rows
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-monthly-counts-per-hour/
    description: dataset page
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-sensor-locations/
    description: sensor locations dataset, used to name locations 1 and 2
---

City of Melbourne, *Pedestrian Counting System (counts per hour)*, the same open dataset as
the [2025 two-sensor extract](melbourne-pedestrian-counting-system-2025.md), which lacks
Bourke Street Mall from 11 November to 31 December 2025. This entry reads the previous
year's season instead.

**What was read:**
- **Coverage** (portal API, aggregate query): the dataset's earliest `sensing_date` is
  2024-10-02, for all sensors and for locations 1 and 2. So October–December 2024 is the
  only earlier pre-Christmas season it holds.
- **Sensor locations** (sensor locations dataset): location 1 is "Bourke Street Mall
  (North)", sensor Bou292_T; location 2 is "Bourke Street Mall (South)", sensor Bou283_T,
  installed 2009-03-30, outdoor, status A, directions East and West.
- **Extract**: 4,366 rows. Each sensor has rows on 91 days, 2 October to 31 December 2024,
  90 of them with all 24 hours; 6 October is incomplete.

**Local summary of complete days** (computed here; every figure is a sum or mean of the
counts, so the corpus tags it [inference]). The baseline is 14 October to 24 November 2024,
six weeks. "Pre-Christmas" is 9 to 23 December.

| Mean daily total | North (1) baseline | North (1) pre-Christmas | South (2) baseline | South (2) pre-Christmas |
|---|---:|---:|---:|---:|
| Monday–Friday | 24,243 (30 days) | 34,238 (11) | 12,886 (30) | 19,131 (11) |
| Saturday | 30,498 (6) | 43,816 (2) | 15,431 (6) | 29,649 (2) |
| Sunday | 26,121 (6) | 36,294 (2) | 13,476 (6) | 21,398 (2) |

Daily totals, North / South:

| Date | Day | North | South |
|---|---|---:|---:|
| 29 Nov | Fri | 43,789 | |
| 14 Dec | Sat | 43,308 | 28,316 |
| 16 Dec | Mon | 23,013 | 11,230 |
| 21 Dec | Sat | 44,323 | 30,982 |
| 23 Dec | Mon | 41,825 | 26,684 |
| 24 Dec | Tue | 41,202 | 22,575 |
| 25 Dec | Wed | 21,888 | 7,532 |
| 26 Dec | Thu | 44,264 | 20,454 |
| 27 Dec | Fri | 37,746 | 20,748 |
| 28 Dec | Sat | 34,224 | 18,598 |
| 31 Dec | Tue | 30,473 | 17,104 |

- **Busiest days.** North: 21 December 44,323, 26 December 44,264, 29 November 43,789.
  South: 21 December 30,982, 14 December 28,316, 23 December 26,684.
- **Busiest hours.** North: 26 December at 14:00, 4,620, then 15:00, 4,550, 13:00, 4,398 and
  16:00, 4,333; the next is 29 November at 17:00, 4,210. South: 21 December at 16:00, 3,021.
  The hour label is the dataset's `hourday`.
- **Baseline peak hours.** North: weekday mean peaks at 13:00, 2,631; Saturday mean at
  15:00, 3,267. South: weekday 13:00, 1,654; Saturday 14:00, 1,705.
- **Christmas Day** peaks late: North at 19:00 (2,064), South at 20:00 (972).
- **Weekly means, North** (ISO weeks 41 to 52, 7 days each): 23,015, 22,323, 24,011, 25,038,
  25,053, 27,113, 28,890, 31,635, 31,218, 34,718, 35,998, 36,104.
- **29 November by hour** (a later local summary). Against the median of the seven Fridays
  from 11 October to 22 November, 29 November counted 43,789 against 26,895 at North (1.63;
  the busiest of those Fridays 32,512) and 21,305 against 14,502 at South (1.47; busiest
  15,953). Hourly ratios at North ran 1.35–1.63 from 09:00 to 17:00, 1.70–2.12 from 18:00 to
  20:00 and 2.46–3.49 from 21:00 to 23:00; 1.87 at 08:00. Of North's excess over the
  hourly medians, 17,478 in all, 4%
  fell before 10:00, 43% at 10:00–16:59, 37% at 17:00–20:59 and 16% at 21:00–23:59; South
  3%, 46%, 34% and 17%. The later Fridays at North counted 30,746 (6 December), 38,059
  (13 December) and 36,827 (20 December).

**Defects noticed:**
- **One season, two sensors.** A single year at one mall; whether other streets or years
  show the same rise is not here.
- **No reasons in the data.** Shop hours, sales, weather and events are not recorded. That
  29 November 2024 was a "Black Friday" sales day, or that 16 December was wet, is not
  established by this source.
- **Public holidays are not flagged.** 25 and 26 December are public holidays only by
  outside knowledge, not read here.
- **Both directions summed**, and the portal states no detection method or accuracy.
- **The North sensor dominates.** South counts run at about half of North, so the two are
  different footways, not repeats.
