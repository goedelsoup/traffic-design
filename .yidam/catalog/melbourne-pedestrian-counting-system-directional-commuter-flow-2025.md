---
name: "City of Melbourne — Pedestrian Counting System (counts per hour), directional counts at Princes Bridge and Southern Cross Station, March–May 2025"
description: "Hourly pedestrian counts split by direction at two sensors, Princes Bridge (North and South) and Southern Cross Station (East and West), 1 March to 31 May 2025, summarised locally into mean Tuesday–Thursday hourly counts by direction."
type: dataset
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: "https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-monthly-counts-per-hour/exports/csv?select=location_id,sensing_date,hourday,direction_1,direction_2,pedestriancount&where=location_id in (5,9) and sensing_date>=date'2025-03-01' and sensing_date<=date'2025-05-31'&delimiter=;"
    description: CSV export as downloaded (query parameters URL-encoded in the request); 4,411 data rows
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-monthly-counts-per-hour/
    description: dataset page
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-sensor-locations/
    description: sensor locations dataset, used to name locations 5 and 9 and their directions
---

City of Melbourne, *Pedestrian Counting System (counts per hour)*, the same open dataset as
the [2025 two-sensor extract](melbourne-pedestrian-counting-system-2025.md) and the
[Bourke Street Mall Christmas extract](melbourne-pedestrian-counting-system-bourke-street-mall-christmas-2024.md).
Those read only the total count; this entry reads the two direction fields as well.

**What was read:**
- **Sensor locations** (sensor locations dataset): location 5 is "Princes Bridge", sensor
  PriNW_T, installed 2009-03-26, outdoor, status A, `direction_1` "North" and `direction_2`
  "South". Location 9 is "Southern Cross Station", sensor Col700_T, installed 2009-03-23,
  outdoor, status A, `direction_1` "East" and `direction_2` "West".
- **Extract**: 4,411 rows, each with `direction_1`, `direction_2` and `pedestriancount`. In
  every row the two directions sum to the total. Location 9 has five incomplete days: 2, 24
  and 26 April, and 5 and 19 May.

**Local summary** (computed here; every figure is a mean of the counts, so the corpus tags it
[inference]). Days are Tuesdays, Wednesdays and Thursdays with all 24 hours: 39 at Princes
Bridge and 37 at Southern Cross Station, 4 March to 29 May 2025. The hour is the hour
starting at `hourday`.

Mean daily total: Princes Bridge North 9,661, South 11,634; Southern Cross Station East
10,759, West 10,439.

| Hour | Princes Bridge North | South | Share North | Southern Cross East | West | Share East |
|---|---:|---:|---:|---:|---:|---:|
| 06 | 51 | 204 | 0.20 | 39 | 295 | 0.12 |
| 07 | 170 | 400 | 0.30 | 76 | 1,286 | 0.06 |
| 08 | 306 | 806 | 0.28 | 132 | 3,410 | 0.04 |
| 09 | 293 | 720 | 0.29 | 186 | 1,989 | 0.09 |
| 10 | 348 | 711 | 0.33 | 197 | 618 | 0.24 |
| 11 | 502 | 774 | 0.39 | 333 | 380 | 0.47 |
| 12 | 683 | 820 | 0.45 | 738 | 663 | 0.53 |
| 13 | 731 | 852 | 0.46 | 554 | 540 | 0.51 |
| 14 | 751 | 744 | 0.50 | 609 | 289 | 0.68 |
| 15 | 840 | 710 | 0.54 | 1,024 | 196 | 0.84 |
| 16 | 1,054 | 739 | 0.59 | 2,497 | 159 | 0.94 |
| 17 | 1,176 | 1,018 | 0.54 | 2,934 | 195 | 0.94 |
| 18 | 682 | 920 | 0.43 | 892 | 139 | 0.87 |
| 19 | 472 | 725 | 0.39 | 248 | 75 | 0.77 |
| 20 | 457 | 470 | 0.49 | 115 | 56 | 0.67 |

## Defects noticed

- **Two sensors, one autumn.** No other season, year or site was read.
- **Hourly, not peak 15 minutes.** The busiest quarter-hour within an hour is not in the data,
  so short surges are averaged away.
- **Where the sensor sits is not described.** The locations dataset gives coordinates and a
  name, not which footway or which side of the station the sensor covers, nor where the
  walkers came from or went.
- **Directions are compass labels.** "East" and "West" at a sensor are its two counting
  directions along the footway; how closely they follow the street's bearing is not stated.
- **Counting method not read.** How the sensors detect and assign a direction, and how
  accurate they are, was not read here.
