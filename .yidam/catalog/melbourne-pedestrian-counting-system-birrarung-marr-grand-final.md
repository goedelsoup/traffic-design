---
name: "City of Melbourne — Pedestrian Counting System (counts per hour), Birrarung Marr sensor (location 161) on the 2025 and 2026 AFL Grand Final days"
description: "Hourly counts, split by the sensor's two directions, at the Birrarung Marr – COM – Pole 1109 sensor, for every hour the dataset holds from 2 October 2024 to 1 October 2026; read for the two Grand Final Saturdays against other Saturdays of August to October."
type: dataset
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: "https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-monthly-counts-per-hour/exports/csv?select=location_id,sensing_date,hourday,direction_1,direction_2,pedestriancount&where=location_id in (123,124,161)"
    description: CSV export as downloaded (query parameters URL-encoded in the request); locations 123 and 124 were downloaded with it but not used
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-sensor-locations/
    description: sensor locations dataset, exported as CSV and used to name location 161 and its directions
---

City of Melbourne, *Pedestrian Counting System (counts per hour)*, open dataset published
on data.melbourne.vic.gov.au, 1,624,126 records, data processed 1 October 2026. Title,
record count and processing date are from the portal's dataset metadata. This is a third
extract of the dataset described in
[the 2025 extract](melbourne-pedestrian-counting-system-2025.md) and
[the New Year's Eve extract](melbourne-pedestrian-counting-system-new-years-eve.md).

**What was read:**
- **Sensor location**: location 161 is "Birrarung Marr - COM - Pole 1109", sensor
  BirArt1109_T, installed 2024-06-04, outdoor, status A, `direction_1` East and
  `direction_2` West, at latitude −37.81851276, longitude 144.97131336.
- **Coverage**: the earliest `sensing_date` for location 161 is 2 October 2024, so the 2024
  Grand Final is not covered. Hours with no row are taken as zero; the 2025 Grand Final day
  lacks only hour 2.
- **Event days**: the dates come from the
  [AFL match reports](afl-2025-2026-grand-final-match-reports.md), not from this dataset,
  which records no events.
- **Hourly counts, Saturday 27 September 2025** (hours 0–23, direction_1 / direction_2):
  - East: 3, 0, 0, 1, 1, 23, 100, 257, 418, 1146, 2540, 5851, 8771, 1694, 246, 284, 155,
    57, 10, 17, 6, 8, 4, 1.
  - West: 3, 1, 0, 0, 0, 3, 56, 224, 520, 307, 357, 266, 109, 233, 245, 214, 285, 5627,
    6154, 461, 129, 94, 88, 13.
  - Day total 36,982.
- **Hourly counts, Saturday 26 September 2026**:
  - East: 9, 1, 0, 3, 5, 16, 71, 154, 213, 628, 1528, 4943, 5827, 749, 129, 143, 151, 128,
    176, 353, 79, 42, 50, 13.
  - West: 17, 8, 1, 3, 7, 1, 17, 78, 310, 118, 164, 104, 21, 116, 119, 122, 151, 4264,
    7755, 1183, 470, 590, 1031, 1201.
  - Day total 33,262.
- **Other Saturdays** (computed here, so the corpus tags it [inference]): every other
  Saturday of August to October with rows for hours 11, 12, 17 and 18 — 12 in 2025 and 8 in
  2026 up to 19 September. Two-direction totals, median (largest):
  - 2025: hour 11, 325 (964); hour 12, 334.5 (1,543); hour 17, 455 (1,725); hour 18, 288
    (1,661).
  - 2026: hour 11, 342 (1,051); hour 12, 395.5 (1,742); hour 17, 390 (1,594); hour 18,
    402.5 (3,538).
- **Busiest days**: the 2025 and 2026 Grand Final Saturdays were the fifth and sixth
  busiest days for location 161 in the extract, below four days in March 2025 and 2026
  and above every January day. [inference]

## Defects

- **Hourly bins.** The peak within an hour, which sets a footway's width, cannot be read.
  [verified]
- **One route of several.** The sensor counts one path; how the rest of the crowd reached
  the ground is not recorded. [verified]
- **Direction headings.** The counts dataset's `direction_1` and `direction_2` are matched
  to the location dataset's East and West by order; neither dataset states the mapping.
  [verified]
- **Two events.** Only two Grand Finals fall inside the sensor's record. [verified]
