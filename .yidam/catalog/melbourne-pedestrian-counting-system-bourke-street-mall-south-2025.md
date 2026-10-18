---
name: "City of Melbourne — Pedestrian Counting System (counts per hour), Bourke Street Mall South, October–December 2025, with the 2024 season re-read"
description: "Hourly pedestrian counts at the mall's South sensor through the 2025 pre-Christmas season, tested before running for a recurrence of the late-November Friday surge seen in 2024, with the same code run on the 2024 season."
type: dataset
obtained: true
retrieved: 2026-10-18
ttl_days: 365
location:
  - kind: url
    value: "https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-monthly-counts-per-hour/exports/csv?select=location_id,sensing_date,hourday,pedestriancount&where=location_id in (1,2) and sensing_date>=date'2025-10-01' and sensing_date<date'2026-01-01'"
    description: "CSV export as downloaded (query parameters URL-encoded in the request); 3,173 data rows (sha256 252dcc9a…)"
  - kind: url
    value: "https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-monthly-counts-per-hour/exports/csv?select=location_id,sensing_date,hourday,pedestriancount&where=location_id in (1,2) and sensing_date>=date'2024-01-01' and sensing_date<date'2025-01-01'"
    description: "the 2024 export, downloaded again; 3,552 data rows (sha256 27b56f87…), now starting on 19 October 2024"
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-monthly-counts-per-hour/
    description: dataset page
---

City of Melbourne, *Pedestrian Counting System (counts per hour)*, the open dataset behind the
[2024 mall season](melbourne-pedestrian-counting-system-bourke-street-mall-christmas-2024.md)
and the [2025 two-sensor extract](melbourne-pedestrian-counting-system-2025.md). That extract
read only the mall's North sensor (location 1), which has no counts from 11 November 2025.
The South sensor (location 2, "Bourke Street Mall (South)") was not read then. It has all
24 hours on every day from 1 October to 31 December 2025 except 5 October, which has 23.

## What was read

Location 2 only, complete days only. Both exports were downloaded on 18 October 2026.

## Set before running

Written before any 2025 Friday was read:

- **Target day.** Friday 28 November 2025. This is the Friday after the fourth Thursday of
  November, the rule that put the 2024 surge on 29 November. The counts record no sales.
- **Baseline.** The Fridays of the six weeks from 13 October to 23 November 2025. For 2024,
  the six weeks from 14 October to 24 November.
- **Primary.** R, the target day's total divided by the median baseline Friday.
- **Rule.** The surge recurs if R ≥ 1.25 and the target day beats every baseline Friday.
- **Checks.**
  1. The same code on 2024 South.
  2. R by hour band.
  3. The Thursday before and the Saturday after.
  4. The Fridays of 5, 12 and 19 December, to tell an event from the season.
  5. The season: weekday and Saturday means for 8–23 December against the baseline weeks;
     Boxing Day.
- **Expectation.** It recurs, with R about 1.3–1.6.

## Primary result

| | 2025 | 2024 |
|---|---:|---:|
| Target Friday | 26,652 | 21,305 |
| Baseline Fridays, complete | 6: 17,489–23,823 | 5: 11,848–15,953 |
| **R** | **1.38** | **1.39** |
| Beats every baseline Friday | yes | yes |
| R, 10:00–16:59 | 1.42 | 1.33 |
| R, 17:00–19:59 | 1.42 | 1.47 |
| R, 20:00–23:59 | 1.27 | 2.40 |
| Thursday before / Saturday after | 1.19 / 1.27 | 1.23 / 1.16 |
| Fridays 5, 12, 19 Dec | 1.42, 1.34, 1.43 | 1.08, 1.43, 1.40 |
| Season weekdays / Saturdays, 8 or 9–23 Dec | 1.55 / 1.79 | 1.45 / 1.92 |
| Boxing Day (Christmas Day) | 33,367 (13,409) | 20,454 (7,532) |

By the rule set before running, the surge recurred in 2025. Check 4 contradicts that reading.
In 2025 the Fridays on either side of 28 November were about as busy as it was:

| Friday | 2025 | Friday | 2024 |
|---|---:|---|---:|
| 14 Nov | 22,655 | 15 Nov | 15,298 |
| 21 Nov | 23,823 | 22 Nov | 15,953 |
| **28 Nov** | **26,652** | **29 Nov** | **21,305** |
| 5 Dec | 27,506 | 6 Dec | 16,495 |
| 12 Dec | 25,839 | 13 Dec | 21,924 |
| 19 Dec | 27,605 | 20 Dec | 21,442 |

Against the mean of the Friday before and the Friday after, the target day was 1.31 in 2024
but 1.04 in 2025. This ratio was added after check 4 was read. The late-trading mark is gone
too: after 20:00 the day ran 2.40 times the baseline in 2024 and 1.27 times in 2025.

So in 2025 the late-November Friday did not stand out at South. It was one step in a season
that began rising in mid-November. The rule as set could not tell a single-day event from
a ramp that starts before the target day, and it called a recurrence that check 4 does not
support. The season itself recurred, at about 1.5 on weekdays and 1.8 on Saturdays.

## Defects noticed

- **South only.** North, the busier sensor and the one where 2024's surge was clearest, has
  no 2025 counts after 10 November.
- **The baseline grew.** Ordinary weekdays at South averaged 16,886 in the 2025 baseline
  weeks, against 13,160 in 2024. That is 28% more, from a cause these counts do not show.
  The 2025 Fridays rose from mid-November, so the six-week baseline mixes ordinary weeks
  with the start of the season.
- **The dataset window moved.** The 2024 export now starts on 19 October 2024, where on
  1 October 2026 it started on 2 October. The portal appears to keep a rolling two years.
  [inference] So the 2024 baseline here has five Fridays, not the seven in the 2024 entry,
  and gives 1.39 at South where that entry gave 1.47. The counts for 29 November are
  identical in both downloads.
- **No reasons in the data.** Sales, trading hours, weather and events are not recorded.
