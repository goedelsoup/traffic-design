---
name: "City of Melbourne — Pedestrian Counting System (counts per hour), 2025 extract for two sensors"
description: "Hourly pedestrian counts from the City of Melbourne open data portal for Southern Cross Station (location 9) and Bourke Street Mall (North) (location 1), all of calendar 2025, downloaded as CSV and summarised locally."
type: dataset
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: "https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-monthly-counts-per-hour/exports/csv?select=location_id,sensing_date,hourday,pedestriancount&where=location_id in (1,9) and sensing_date>=date'2025-01-01' and sensing_date<date'2026-01-01'"
    description: CSV export as downloaded (query parameters URL-encoded in the request)
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-monthly-counts-per-hour/
    description: dataset page
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-sensor-locations/
    description: sensor locations dataset, used to name locations 1 and 9
---

City of Melbourne, *Pedestrian Counting System (counts per hour)*, open dataset published
on data.melbourne.vic.gov.au, owner "City of Melbourne Open Data Team", 1,623,914 records,
data processed 30 September 2026. Title, owner, record count and processing date are from
the portal's dataset metadata.

**What was read:**
- **Dataset description** (portal metadata): "hourly pedestrian counts since 2009 from
  pedestrian sensor devices located across the city"; "Where no pedestrians have passed
  underneath a sensor during an hour, a count of zero will be shown"; "Directional readings
  are not included". Each row is the "Total hourly sensor count of pedestrians".
- **Sensor locations** (sensor locations dataset): location 9 is "Southern Cross Station",
  sensor Col700_T, installed 2009-03-23, outdoor, status A, directions East and West;
  location 1 is "Bourke Street Mall (North)", sensor Bou292_T, installed 2009-03-24,
  outdoor, status A, directions East and West.
- **Extract**: 16,254 data rows. Southern Cross has rows on all 365 days of 2025, 342 of
  them with all 24 hours; Bourke Street Mall has rows on 314 days, 311 complete.
- **Local summary of complete days** (computed here; every figure is arithmetic on the
  counts, so the corpus tags it [inference]):
  - Southern Cross, 240 weekdays: mean daily total 16,581, median 17,851. Mean hourly share
    peaks at 8:00 (16.1%, mean 2,666), then 17:00 (14.2%), 16:00 (12.3%), 9:00 (9.9%);
    12:00 carries 6.9%. Mean daily total by weekday: Monday 14,255, Tuesday 19,406,
    Wednesday 18,334, Thursday 19,416, Friday 11,585.
  - Southern Cross, 102 weekend days: mean 2,460, median 2,086; Saturday 2,841, Sunday
    2,079. The highest hourly share is 7.4% at 18:00.
  - Bourke Street Mall, 223 weekdays: mean 22,704. Peak share 13:00 (11.4%, mean 2,583),
    12:00 (10.7%), 17:00 (10.4%).
  - Bourke Street Mall, 88 weekend days: mean 25,647; Saturday 28,713, Sunday 22,439.
    Peak share 15:00 (11.7%, mean 3,010). Weekday means: Monday 20,199, Tuesday 20,963,
    Wednesday 21,724, Thursday 24,477, Friday 26,065.
- **Hour against the peak hour** (a later local summary, same complete days): mean count at
  each hour as a share of the mean count at the peak hour, and the per-day median of that
  hour's count over the day's own busiest hour (10th–90th percentile in brackets).
  - Bourke Street Mall, weekdays (peak 13:00): 8:00 0.17, per day 0.17 (0.13–0.20); 12:00
    0.94, per day 0.93 (0.84–1.00); 17:00 0.92, per day 0.91 (0.77–1.00); 18:00 0.69.
  - Bourke Street Mall, weekends (peak 15:00): 8:00 0.06; 12:00 0.82, per day 0.80
    (0.73–0.89); 17:00 0.77, per day 0.76 (0.63–0.87). The weekday 13:00 mean, 2,583, is 0.86
    of the weekend 15:00 mean, 3,010.
  - Southern Cross, weekdays (peak 8:00): 12:00 0.43, per day 0.42 (0.35–0.63); 17:00 0.88,
    per day 0.89 (0.69–0.98); 13:00 0.32.

- **Monday and Friday by hour** (a later local summary, 2026-10-03, same complete weekdays).
  The reader removed eleven Victorian public holidays falling on weekdays in 2025 (1 and 27
  January, 10 March, 18, 21 and 25 April, 9 June, 26 September, 4 November, 25 and 26
  December), a list from general knowledge, not from a source held here. Each figure is the
  Monday or Friday mean count in those hours over the Tuesday–Thursday mean.
  - Southern Cross, n = 42 Mondays, 46 Fridays, 141 Tuesday–Thursday days (midweek mean
    19,344 a day). Friday: whole day 0.64; 6:00–7:59 0.58; 8:00 0.54; 9:00 0.59; 10:00–15:59
    0.78; 12:00 0.80; 16:00 0.56; 17:00 0.48; 18:00 0.61; 19:00–23:59 1.16. Monday: day 0.79;
    8:00 0.76; 12:00 0.84; 17:00 0.83; 19:00–23:59 0.67.
  - Of Southern Cross's Friday shortfall, 6,953 a day, 5,771 (83%) falls in 7:00–9:59 and
    16:00–18:59, hours that carry 65.5% of the midweek day. On Mondays it is 2,655 of 3,985
    (67%).
  - Bourke Street Mall, n = 40 Mondays, 42 Fridays, 132 midweek days (mean 22,398). Friday:
    day 1.18; 8:00 0.91; 12:00 0.98; 17:00 1.10; 19:00–23:59 1.76. Monday: day 0.90.
- **Southern Cross Friday morning through the year** (a later local summary, same complete
  weekdays and public holidays removed). The Friday 08:00 count over the Tuesday–Thursday
  08:00 mean, by month from January to December: 0.43, 0.55, 0.56, 0.59, 0.53, 0.52, 0.46,
  0.54, 0.56, 0.53, 0.54, 0.74. The reader split days by Victorian school holidays (1–27
  January, 5–21 April, 28 June–13 July, 20 September–5 October, 20–31 December), also from
  general knowledge. Intervals are 95% bootstrap intervals over days.
  - Term weeks, 38 Fridays and 112 midweek days: Friday 0.537 (0.516–0.559), Monday 0.765
    (0.733–0.795). School holidays, 8 Fridays and 29 midweek days: Friday 0.533
    (0.375–0.700), Monday 0.784.
  - Each Friday against its own week's midweek days, 37 term weeks: median 0.54,
    interquartile range 0.51–0.56, range 0.44–0.63.
  - School holidays against term at 08:00: midweek 0.749 (0.624–0.863), Friday 0.743
    (0.539–0.906). The midweek 08:00 mean was 3,406 in term and 2,550 in holidays.
- **Weekday hours across the autumn clock change** (a later local summary). Daylight saving
  ended in Victoria on Sunday 6 April 2025 (the date is the reader's). Weekday hourly totals,
  both directions summed, from Bourke Street Mall North (location 1) in this extract, from
  locations 20 and 132 in [the Chinatown extract](melbourne-pedestrian-counting-system-chinatown-night-2025.md)
  and from locations 5, 14 and 29 in [the river bridges extract](melbourne-pedestrian-counting-system-river-bridges-directional-2025.md);
  Southern Cross (9) and locations 8 and 138 were dropped for incomplete days. Public holidays
  10 March, 18, 21 and 25 April were removed. By the reader's reckoning of sunset, the 18:00
  hour went from light to dark. Each figure is the after/before ratio at that hour divided by
  the same ratio for a control: 12:00–15:59 (light in both) or 21:00–23:59 (dark in both),
  with 95% bootstrap intervals over days.

  | Windows (weekdays before / after) | 18:00, against light | 18:00, against dark |
  |---|---|---|
  | 17 March–4 April against 22 April–9 May, term (15 / 13) | 0.857 (0.766–0.964) | 1.000 (0.790–1.256) |
  | 24 March–4 April against 22 April–2 May, term (10 / 8) | 0.797 (0.711–0.896) | 0.939 (0.706–1.250) |
  | 24 March–4 April against 7–17 April, school holidays (10 / 9) | 0.860 (0.749–0.975) | 1.008 (0.759–1.357) |

  In the first pair the controls themselves moved, light ×0.877 and dark ×0.751; 16:00 and
  17:00 against the light control were 0.998 and 0.994, and 19:00 0.789 (0.662–0.939). By
  sensor, 18:00 against light in the first pair: location 29 0.72, 5 0.82, 1 0.83, 14 0.94,
  20 and 132 0.96.

**Defects noticed:**
- No year before October 2024 could be read from the same export, so the Friday pattern
  cannot be compared with one from before the pandemic.
- Public holidays are not flagged and are counted here with their weekday; the largest
  Southern Cross weekday hour, 4,513, falls on 1 January 2025.
- Counts are summed over both directions, so the share of arrivals against departures at
  the station cannot be separated.
- The portal states no detection method or accuracy; the Liddle et al. 2025 paper calls it
  "likely" Doppler radar.
- Bourke Street Mall has no rows from 11 November to 31 December 2025 (51 days), so the
  extract misses its pre-Christmas trading season.
