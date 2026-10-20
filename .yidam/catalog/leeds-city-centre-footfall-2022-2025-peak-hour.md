---
name: "Leeds City Council — Leeds city centre footfall data (hourly camera counts), August–October 2022–2025, each counter's hours against its weekday peak hour"
description: "Weekday hours as a share of each counter's peak hour at the 8 Leeds city-centre counters, August–October 2025 and the same months of 2022–2024, by the Melbourne every-sensor method; set before running, with the Saturday peak as a check."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://datamillnorth.org/dataset/leeds-city-centre-footfall-data
    description: "Data Mill North, Leeds City Council, \"Leeds city centre footfall data\"; the same 579 CSV files as the clock-change reading"
  - kind: url
    value: https://ckan.publishing.service.gov.uk/api/3/action/package_show?id=leeds-city-centre-footfall-data
    description: "the dataset's resource list as read from the government CKAN mirror, 582 resources (sha256 of the listing e2fea011…; of the 579 CSVs concatenated in name order 8d08e23f…)"
---

Leeds City Council, *Leeds city centre footfall data*, open data on Data Mill North,
published under the Open Government Licence, read a second time. The
[clock-change reading](leeds-city-centre-footfall-2008-2025-clock-change.md) describes the
files and their layouts. The test repeats the hour-against-peak method of the
[Melbourne every-sensor reading](melbourne-pedestrian-counting-system-grand-final-all-sensors.md)
on British shopping streets.

## What was read

- **Counts.** Hourly counts per counter, in and out summed, unfactored. A day is complete
  with all 24 hours present and a total above zero.
- **Counters.** The 8 counters of the weekly files from 2020: Albion Street at Bond Street,
  Albion Street at McDonalds, Briggate M&S, Briggate at Swan Street, Commercial Street at
  Sharps, Headrow at Broadgate, Headrow at Lands Lane and Park Row. All are on the retail
  core; their mean weekday totals in August–October 2025 ran from 16,083 to 37,094.
- **Calendar.** English bank holidays from the Python `holidays` package.

## Set before running

Written before any hourly profile was computed:

- **Method.** Monday–Friday, bank holidays dropped, complete days only. Each counter's peak
  hour is the highest hour of its mean weekday profile, and each hour is a share of that peak.
- **Primary.** August–October 2025, counters with at least 30 complete weekdays and a mean
  of at least 2,000 a day. The 17:00 share: median, 10th–90th percentile, minimum, counters
  within 10% and within 20%; also 12:00, 08:00, and 17:00 as the median of daily shares.
- **Checks.**
  1. August–October of 2022, 2023 and 2024.
  2. The whole of 2025.
  3. 8 September to 17 October 2025, clear of the summer holidays and the autumn half-term,
     since Leeds term dates were not read; at least 20 complete weekdays.
  4. The weekday 17:00 mean against the counter's Saturday peak hour, August–October 2025.
- **Expectation.** On the retail core most counters peak at 12:00–14:00 and a 17:00 count
  falls short: median 0.75–0.90, within 10% at under half.

## Primary result

8 counters, 65 complete weekdays each. Peak hour: 12:00 at 3, 13:00 at 2, 16:00 at 2,
17:00 at 1.

| Hour, share of peak | Median | 10th–90th percentile | Minimum | Within 10% | Within 20% |
|---|---:|---|---:|---:|---:|
| **17:00** | **0.864** | **0.791–0.963** | **0.775** | **3 of 8** | **6 of 8** |
| 17:00, median of daily shares | 0.818 | 0.750–0.936 | 0.745 | 2 of 8 | 5 of 8 |
| 12:00 | 0.976 | 0.872–1.000 | 0.803 | 7 of 8 | 8 of 8 |
| 08:00 | 0.286 | 0.251–0.473 | 0.223 | 0 of 8 | 1 of 8 |

17:00 against the peak, by when the counter peaks: 12:00–13:00, 5 counters, 0.775–0.892
(Albion Street at Bond Street 0.775, Headrow at Lands Lane 0.798, Briggate M&S 0.834,
Commercial Street at Sharps 0.836, Headrow at Broadgate 0.892), none within 10%; 16:00–17:00,
3 counters, 0.929–1.000 (Albion Street at McDonalds, Briggate at Swan Street, Park Row), all
within 10%.

On the retail core a weekday 17:00 count fell short of the peak hour by about a seventh, at
the middle of the range expected. It came within 10% only where the counter peaks in the
afternoon, as in Melbourne.

## Checks after the primary result

- **Other years, August–October**, 17:00 share: 2022, median 0.861 at the 8 counters, within
  10% at 3 and 20% at 7; 2023, 0.897, 4 and 8; 2024, 0.853, 2 and 6. 12:00 had a median of
  0.95–0.99 in each year.
- **All of 2025**: 0.869, within 10% at 4 and 20% at 5, minimum 0.615 at Albion Street at
  Bond Street.
- **Term weeks, 8 September to 17 October 2025**, 30 weekdays: 0.860, within 10% at 2 and
  20% at 7. Peak hour 12:00 at 3 counters and 16:00 at 5.
- **Against the Saturday peak hour.** Every counter's Saturday peak came at 14:00–18:00,
  and Saturday totals ran 1.20–1.45 times the weekday mean. The weekday 17:00 mean came to a
  median 0.669 of the Saturday peak hour, 0.563–0.950, within 10% only at Park Row.

## Defects noticed

- **Old counter names in 2022.** In August–October 2022 five older names (Albion Street
  South, Briggate, Briggate at McDonalds, Dortmund Square, Headrow) carry profiles whose shares
  match a current counter's to three decimals, and two match its totals too. They were
  treated as copies and left out; the 2022 figures are for the 8 current counters.
- **One kind of street.** All 8 counters are on shopping streets in one city centre. No
  business-district or convenience street is counted, so the three British types of the
  footfall archetypes are tested for one only.
- **Peak hours near the boundary.** Several counters have 12:00 and 13:00, or 16:00 and
  17:00, within a few percent of each other, so a counter's peak hour can move between years
  without its shape changing.
- **No term dates.** The term-week window was set from the usual calendar, not from Leeds'
  published dates.
