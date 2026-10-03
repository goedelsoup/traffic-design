---
name: "City of Melbourne — Pedestrian Counting System (counts per hour), December extracts for three riverside sensors around two New Year's Eves"
description: "Hourly pedestrian counts, with the two directional readings for the evening and midnight hours, at Princes Bridge (location 5), Southbank Promenade (location 35) and Flinders St–ACMI (location 72), for 1 December 2024 to 7 January 2025 and 1 December 2025 to 2 January 2026, downloaded as CSV and summarised locally."
type: dataset
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: "https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-monthly-counts-per-hour/exports/csv?select=location_id,sensing_date,hourday,pedestriancount&where=location_id in (5,35,72) and sensing_date>=date'2024-12-01' and sensing_date<date'2025-01-08'"
    description: first CSV export as downloaded (query parameters URL-encoded in the request); a second used the dates 2025-12-01 to 2026-01-03, a third added direction_1 and direction_2 for hours 0–2 and 19–23 on 31 December and 1 January of both years, and a fourth asked the records API for each sensor's three largest hours from 2025-01-01 to 2026-01-01
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-monthly-counts-per-hour/
    description: dataset page
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-sensor-locations/
    description: sensor locations dataset, used to name locations 5, 35 and 72 and their directions
  - kind: url
    value: https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-monthly-counts-per-hour
    description: counts dataset metadata (description and field list), read 2026-10-03
  - kind: url
    value: https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-sensor-locations
    description: sensor locations dataset metadata (description and field list), read 2026-10-03
---

City of Melbourne, *Pedestrian Counting System (counts per hour)*, open dataset published
on data.melbourne.vic.gov.au, 1,623,914 records, data processed 30 September 2026. Title,
record count and processing date are from the portal's dataset metadata. This is a second
extract of the dataset described in
[the 2025 extract](melbourne-pedestrian-counting-system-2025.md).

**What was read:**
- **Field metadata**: `direction_1` is "Direction 1 sensor reading (count of pedestrians)",
  `direction_2` likewise for direction 2, and `pedestriancount` is labelled
  "Total_of_Directions". `hourday` has no description.
- **Sensor locations**: location 5 is "Princes Bridge", sensor PriNW_T, installed
  2009-03-26, directions North and South; location 35 is "Southbank Promenade", sensor
  SouthB_T, installed 2016-04-11, note "Device replaced with two new sensors on 15-4-21",
  directions East and West; location 72 is "Flinders St- ACMI", sensor ACMI_T, installed
  2020-11-30, directions East and West. All three are outdoor with status A.
- **Coverage**: the earliest `sensing_date` in the whole dataset is 1 October 2024, so no
  earlier New Year's Eve can be drawn from it. All three sensors have 24 hours on 31
  December and 1 January of both years.
- **Hourly counts on 31 December and 1 January** (hours 0–23, as downloaded):
  - Princes Bridge, 31 Dec 2024: 160, 78, 49, 34, 31, 63, 121, 214, 397, 782, 1336, 2155,
    2727, 3563, 2614, 2915, 3916, 3953, 4413, 2720, 224, 617, 562, 442.
  - Princes Bridge, 1 Jan 2025: 1044, 398, 1398, 730, 292, … (hour 2 the largest of the
    small hours).
  - Princes Bridge, 31 Dec 2025: … hours 18–23: 3119, 1055, 435, 1187, 1419, 344; 1 Jan
    2026 hours 0–2: 2926, 2724, 1023.
  - Southbank Promenade, 31 Dec 2024 hours 17–23: 4402, 5175, 6283, 7076, 5445, 5045,
    4968; 1 Jan 2025 hours 0–2: 3257, 4238, 2029.
  - Southbank Promenade, 31 Dec 2025 hours 17–23: 4040, 4537, 6162, 7117, 4521, 5168,
    4579; 1 Jan 2026 hours 0–2: 3560, 2752, 1078.
  - Flinders St–ACMI, 31 Dec 2024 hours 19–23: 729, 291, 871, 751, 396; 1 Jan 2025 hours
    0–2: 1483, 1296, 263.
  - Flinders St–ACMI, 31 Dec 2025 hours 19–23: 1411, 1488, 2181, 1214, 62; 1 Jan 2026
    hours 0–2: 3976, 829, 176.
- **Directional readings** (direction_1 / direction_2): Princes Bridge 1 Jan 2026 hour 0,
  2162 / 764, and hour 1, 2168 / 556; Flinders St–ACMI 1 Jan 2026 hour 0, 961 / 3015, and
  1 Jan 2025 hour 1, 171 / 1125; Flinders St–ACMI 31 Dec 2024 hours 20–22, 263 / 28,
  845 / 26 and 723 / 28.
- **Local summary** (computed here; every figure is arithmetic on the counts, so the corpus
  tags it [inference]). Baseline is 2–30 December of the same year, complete days only (29
  days at locations 5 and 35; 28 and 25 at location 72):
  - Mean hour 0 / hour 1 counts: Princes Bridge 443 / 163 (2024) and 487 / 195 (2025);
    Southbank 696 / 280 and 409 / 153; ACMI 105 / 38 and 75 / 28.
  - Mean hour 20 counts: Princes Bridge 2,917 (2024) and 2,823 (2025); Southbank 3,754
    and 3,740; ACMI 578 and 507.
  - Mean daily totals: Princes Bridge 35,488 and 35,932; Southbank 44,125 and 42,887; ACMI
    9,240 and 9,010. New Year's Eve daily totals: Princes Bridge 34,086 and 31,682;
    Southbank 62,751 and 57,585; ACMI 8,275 and 11,867. The largest December daily totals
    were Princes Bridge 52,637 and 50,313, Southbank 56,802 and 55,617.
  - Mean Southbank total for hours 0–2: 1,079 (2024) and 627 (2025).
- **Largest hours, 1 January 2025 to 1 January 2026** (a fourth query, ordered by count):
  Flinders St–ACMI 3,976 (1 Jan 2026, hour 0), then 3,645 and 3,348 (14 Nov 2025, hours 20
  and 19); Southbank Promenade 9,836 (6 Apr 2025, hour 9), then 7,117 (31 Dec 2025, hour 20);
  Princes Bridge 7,381 (15 Mar 2025, hour 18), then 6,270 (20 Dec 2025, hour 21).

- **Dataset descriptions** (portal metadata, read 2026-10-03). The counts dataset: "The
  sensor_id column can be used to merge the data with the Pedestrian Counting System - Sensor
  Locations dataset which details the location, status and directional readings of sensors."
  Its fields are `direction_1`, "Direction 1 sensor reading (count of pedestrians)", and
  `direction_2` likewise. The locations dataset "contains status, location and directional
  information for each pedestrian sensor device"; sensors "record bi-directional pedestrian
  movements through the zone"; its fields are `direction_1`, "Direction 1 of the sensor
  reading", and `direction_2`, "Direction 2 of the sensor reading". Neither field list has a
  `sensor_id` column; both have `location_id`.

**Defects noticed:**
- The dataset does not say whether hour 0 means 00:00–00:59 or the hour ending at 00:00,
  nor what time zone `sensing_date` uses. The corpus reads hour 0 as the hour starting at
  midnight local time, which is an assumption.
- The dataset does not say which of `direction_1` and `direction_2` corresponds to the
  sensor-location dataset's "direction_1" and "direction_2" columns in so many words. The
  field descriptions name the same "Direction 1" and "Direction 2" in both, and the counts
  description points to the locations dataset for "directional readings", so matching by
  name is how the publisher's wording reads; it is still not stated outright.
- The counts description names "The sensor_id column" as the join key, but neither field
  list has one; the shared column is `location_id`.
- The counts description still says "Directional readings are not included, though we hope
  to make this available later in the year", yet the dataset carries `direction_1` and
  `direction_2`, and the extracts above returned values for them. The note is stale.
- Neither dataset records events, closures, or fireworks times, so nothing in this extract
  says why the evening and midnight hours differ from the baseline.
- The Princes Bridge hour 20 count of 224 on 31 December 2024 is under a tenth of its
  December mean; whether the footway was closed, the sensor obstructed, or the crowd
  stationary underneath is not recorded.
