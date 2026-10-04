---
name: "City of Melbourne — Pedestrian Counting System (counts per hour), 2025 extract for Chinatown-Lt Bourke St and King St-La Trobe St"
description: "Hourly pedestrian counts for all of 2025 at an entertainment-district sensor (Chinatown-Lt Bourke St, location 20) and a business-district sensor (King St at La Trobe St, location 132), downloaded as CSV and summarised locally by night of the week."
type: dataset
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: "https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-monthly-counts-per-hour/exports/csv?select=location_id,sensing_date,hourday,pedestriancount&where=location_id in (20,132) and sensing_date>=date'2025-01-01' and sensing_date<date'2026-01-01'"
    description: CSV export as downloaded (query parameters URL-encoded in the request)
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-sensor-locations/
    description: sensor locations dataset, used to name locations 20 and 132
---

City of Melbourne, *Pedestrian Counting System (counts per hour)*, open dataset published
on data.melbourne.vic.gov.au, 1,624,126 records, data processed 1 October 2026. Record count
and processing date are from the portal's dataset metadata. The dataset description and its
defects are recorded in the
[2025 extract for two other sensors](melbourne-pedestrian-counting-system-2025.md); this entry
covers a second extract from the same dataset.

**What was read:**
- **Sensor locations** (sensor locations dataset): location 20 is "Chinatown-Lt Bourke St
  (South)", sensor LtB170_T, installed 2013-09-06, outdoor, status A, directions East and
  West. Location 132 is "I-Hub Corner of King Street and Latrobe Street (317-335 King)",
  sensor King335_T, installed 2023-09-25, outdoor, status A, directions North and South.
- **Extract**: 17,511 data rows, 8,753 for location 20 and 8,758 for location 132. Both have
  rows on all 365 days; 361 days are complete (24 hours) at location 20 and 363 at 132.
- **Local summary** (computed here; every figure is arithmetic on the counts, so the corpus
  tags it [inference]). A "night" is 22:00–02:59: the hours starting 22 and 23 on one date
  and 0, 1 and 2 on the next. It is named by the first date, and only nights with both dates
  complete are kept.
  - Chinatown, mean night total by night of the week: Monday 363, Tuesday 430, Wednesday 528,
    Thursday 1,243, Friday 2,262, Saturday 3,308, Sunday 509. As a share of the 24 hours from
    06:00 on the first date: 6.5%, 6.8%, 7.4%, 14.6%, 21.1%, 25.3%, 6.3%.
  - Chinatown, median night total: Monday 300.5 (50 nights; range 198–1,077), Friday 2,151
    (52; 998–3,730), Saturday 3,315 (51; 1,719–4,709).
  - Chinatown, median hourly count on Saturday nights, hours 20 to 5: 1,022, 894, 936, 815,
    723, 424, 292, 227, 114, 46. On Monday nights: 484, 348, 168, 64, 36, 18, 12, 9, 8, 9.
  - Chinatown, mean daily total by calendar day: Monday 5,619, Saturday 12,182. Every day's
    highest mean hour is 18:00 or 19:00.
  - King St-La Trobe St, mean night total: Monday 301, Saturday 620; share of the 24 hours
    7.8% and 14.4%. Weekday highest mean hour is 17:00 or 13:00.

- **Before Christmas 2025, away from the mall** (a later local summary). Complete days
  only. Baseline 13 October–23 November 2025 without 4 November (Melbourne Cup holiday);
  pre-Christmas 9–23 December 2025; the windows of the
  [Bourke Street Mall 2024 reading](melbourne-pedestrian-counting-system-bourke-street-mall-christmas-2024.md).
  Ratios of mean daily counts, with percentile intervals from 2,000 bootstrap resamples of
  days. Southern Cross (location 9) is taken from the
  [2025 extract](melbourne-pedestrian-counting-system-2025.md).

  | Sensor | Weekdays | Saturdays | Sundays |
  |---|---|---|---|
  | Chinatown-Lt Bourke St (20) | 7,530 → 8,627, 1.15 (0.98–1.34) | 11,476 → 12,752, 1.11 (1.03–1.24) | 9,554 → 10,700, 1.12 (0.94–1.32) |
  | King St-La Trobe St (132) | 4,433 → 4,307, 0.97 (0.91–1.04) | 4,452 → 4,190, 0.94 | 3,767 → 3,355, 0.89 |
  | Southern Cross Station (9) | 17,982 → 15,182, 0.84 (0.66–1.02) | 3,923 → 2,397, 0.61 (0.43–0.85) | 1,716 → 1,766, 1.03 |

  Pre-Christmas weekday counts run on 8 days at location 20 and 11 at the others. Friday 28
  November 2025 against the median of the six baseline Fridays: location 20, 10,176 against
  10,317 (0.99); location 132, 4,130 against 4,860 (0.85); location 9, 13,164 against 12,904
  (1.02, five baseline Fridays). Boxing Day 2025 at location 20: 10,095; Saturday 27
  December, 12,379.

**Defects noticed:**
- The dataset does not say what draws people to either location. That location 20 lies in a
  restaurant and bar district is taken from its name, not from any land-use data.
- Public holidays and events are not flagged. The highest Monday night at Chinatown, 1,077,
  began on 24 November 2025; the lowest Friday, 998, was Boxing Day.
- Counts are summed over both directions, so arrivals cannot be told from departures.
- The two sensors face different directions of travel (East–West against North–South) and
  sit on streets of different kinds, so the contrast between them is descriptive only.
