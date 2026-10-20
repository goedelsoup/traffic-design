---
name: "Leeds City Council — Leeds city centre footfall data (hourly camera counts), 2008–2025, the fortnight before Christmas against a mid-October to late-November baseline"
description: "Daily footfall at up to 16 Leeds city-centre counters over 16 seasons, 9–23 December against 14 October–24 November, by the Bourke Street Mall code; a rate ratio set before running, with Black Friday, Boxing Day and Sundays as checks."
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
published under the Open Government Licence, read a third time. The
[clock-change reading](leeds-city-centre-footfall-2008-2025-clock-change.md) describes the
files and their layouts. The test repeats the windows of the
[Bourke Street Mall reading](melbourne-pedestrian-counting-system-bourke-street-mall-christmas-2024.md)
on British shopping streets.

## What was read

- **Counts.** Daily totals per counter, the sum of the hourly in and out counts. A day is
  complete with all 24 hours present and a total above zero.
- **Counters.** 2008–2019, every counter with enough complete days. From 2020, only the 8
  current counters, since five older names copy their profiles (see the
  [peak-hour reading](leeds-city-centre-footfall-2022-2025-peak-hour.md)).
- **Calendar.** English bank holidays from the Python `holidays` package.

## Set before running

Written before any October–December count was compared:

- **Windows.** Baseline 14 October to 24 November; pre-Christmas 9 to 23 December. Weekdays
  and Saturdays apart. Bank holidays dropped.
- **Years.** 2008–2025. 2020 dropped, since England's second lockdown, 5 November to
  2 December, closed shops in the baseline.
- **Primary.** A Mantel–Haenszel rate ratio of the mean daily total, pre-Christmas against
  baseline, over counter × year strata. A counter-year needs at least 20 baseline and 8
  pre-Christmas weekdays, or 4 and 1 Saturdays. The 95% interval comes from a bootstrap over
  dates within year and window, 1,000 draws, percentile.
- **Checks.**
  1. Each year.
  2. The baseline without 25–31 October, the usual autumn half-term.
  3. Without 2021, the Omicron December.
  4. Black Friday, the Friday after the fourth Thursday of November, from 2014: its total
     against the median baseline Friday of the same counter, pooled. It is called a surge if
     the pooled ratio is at least 1.25 and the day beats every baseline Friday at most
     counters. Also against the mean of the Fridays a week before and after.
  5. Boxing Day against the baseline Saturday mean, and its busiest hour against the
     baseline Saturday's peak hour.
  6. Sundays, as Saturdays.
- **Amendment, before any count was compared.** December 2018 and 2019 hold hourly data,
  so 2017–2019 enter on the same terms as 2008–2016. 2017 has none.
- **Expectation.** A rise smaller than the mall's: weekdays 1.15–1.40, Saturdays 1.15–1.50.

## Primary result

16 counters, 123 counter-years, 16 seasons: 2008–2025 without 2017 and 2020.

| Comparison | Rate ratio | 95% interval |
|---|---:|---:|
| **Weekdays, 9–23 December against 14 October–24 November** | **1.256** | **1.227–1.287** |
| **Saturdays** | **1.106** | **1.067–1.148** |
| Weekdays, baseline without 25–31 October | 1.298 | 1.263–1.327 |
| Saturdays, baseline without 25–31 October | 1.098 | 1.055–1.142 |
| Weekdays, without 2021 | 1.272 | 1.242–1.305 |
| Saturdays, without 2021 | 1.116 | 1.072–1.162 |
| Sundays | 1.314 | 1.276–1.350 |

Checks used 400 bootstrap draws each.

Weekdays in the fortnight before Christmas carried about a quarter more walkers than the
autumn baseline, inside the range expected. Saturdays rose by about a tenth, below it.
Sundays rose by about a third.

## Checks after the primary result

- **By year**, weekdays / Saturdays: 2008 1.557 / 1.245, 2009 1.472 / 1.236, 2010 1.362 /
  1.070, 2011 1.438 / 1.224, 2012 1.274 / 1.093, 2013 1.284 / 1.223, 2014 1.169 / 1.106,
  2015 1.263 / 1.011, 2016 1.224 / 1.079, 2018 1.262 / 1.065, 2019 1.198 / 1.099,
  2021 1.032 / 0.949, 2022 1.088 / 0.987, 2023 1.239 / 1.070, 2024 1.105 / 1.086,
  2025 1.105 / 1.093. The weekday rise was largest in 2008–2011, at 1.36–1.56, and was
  1.03–1.24 in 2021–2025.
- **Black Friday, 2014–2025, as set.** Pooled, 1.330 times the median baseline Friday, and
  above every baseline Friday at 47 of 76 counter-years: a surge by the pre-set rule. Against
  the Fridays a week either side it was 1.265.
- **Black Friday by year, added after the check was set**, against the median baseline Friday
  / the neighbouring Fridays: 2010 1.196 / 1.219, 2011 1.117 / 0.898, 2012 0.998 / 0.893,
  2013 1.259 / 1.102, 2014 1.369 / 1.254, 2015 1.507 / 1.391, 2016 1.464 / 1.493,
  2018 1.392 / 1.248, 2019 1.538 / 1.369, 2021 1.196 / 1.157, 2022 1.150 / 1.186,
  2023 1.339 / 1.231, 2024 1.223 / 1.207, 2025 1.237 / 1.145. The share of the day's walkers
  after 17:00 rose from 0.16–0.18 in 2010–2012 to 0.31–0.33 in 2023–2025.
- **Boxing Day** carried 0.38–0.84 of a baseline Saturday's walkers in every year, and its
  busiest hour 0.59–0.93 of the baseline Saturday's peak hour. Its busiest hour was 13:00 in
  most years to 2019 and 14:00–15:00 in 2023–2025.

## Defects noticed

- **Shopping streets only.** All counters are on the retail core of one city.
- **No reasons in the data.** Shop hours, sales, Christmas markets, light switch-ons and
  weather are not recorded. That the Friday after the fourth Thursday of November is a sales
  day in Britain, and from which year, is outside knowledge.
- **Counters change between eras.** Up to 16 counters in 2008–2019 and the 8 current ones
  from 2021; the trend across years mixes a change of counters with a change of habit.
- **Boxing Day falls on any weekday.** Comparing it with a baseline Saturday mixes the day of
  the week with the holiday.
- **Daily totals, both directions summed**, so a walker who passes a counter twice counts
  twice.
