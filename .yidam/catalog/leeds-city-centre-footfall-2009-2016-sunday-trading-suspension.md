---
name: "Leeds City Council — Leeds city centre footfall data (hourly camera counts), 2009–2016, Sundays during the 2012 suspension of large-shop Sunday trading hours"
description: "Sunday footfall as a share of the same week's Monday–Saturday mean at 8 Leeds city-centre counters, on the eight Sundays of 22 July–9 September 2012, when the large-shop Sunday hours limit was lifted, against the same weeks of 2009–2011 and 2013–2016; whether trading hours set the British Sunday dip, set before running."
type: dataset
obtained: true
retrieved: 2026-10-21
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
published under the Open Government Licence. The
[clock-change reading](leeds-city-centre-footfall-2008-2025-clock-change.md) describes the
files. The British centres have a Sunday dip of 26–32% against Melbourne's 5%, and no source
held trading hours. In England a large shop may open on a Sunday for only six hours between
10 am and 6 pm, and in 2012 that limit was lifted for eight Sundays
([the Acts](sunday-trading-act-1994-and-2012-olympic-suspension.md)). The test was written
after the Acts and the coverage of the counts were read, and before any count was looked at.

## What was read

- **Counts.** Daily totals per counter, 2009–2016, at the 8 counters of those years. A day is
  complete with all 24 hours present and a total above zero.
- **Weeks.** Monday to Sunday, at one counter, with all seven days complete. Weeks holding an
  English bank holiday are left out on both sides.
- **Exposed.** Weeks whose Sunday fell from 22 July to 9 September 2012. Seven of the eight
  qualified, since the August bank holiday fell in the eighth. There were 56 counter-weeks.
- **Reference.** Weeks whose Sunday fell in the same calendar window in 2009–2011 and
  2013–2016: 335 counter-weeks.

## Set before running

- **Measure.** A counter-week's Sunday total ÷ the mean of its Monday–Saturday totals.
- **Primary.** A ratio of mean Sunday shares, 2012 against the other years, within strata of
  counter, with weights of exposed × reference ÷ all. The 95% interval is by bootstrap over
  weeks within year, 1,000 draws.
- **Checks** (400 draws). 1. The share of Sunday walkers outside 10:00–17:59, as a difference
  in percentage points, where longer opening should show. 2. Placebo: Saturday ÷ the
  Monday–Friday mean, the same weeks and contrast. 3. Placebo: Sundays of 3 June–15 July and
  16 September–28 October 2012, with the limit in force, against the same windows of other
  years. 4. Sunday 10:00–17:59 ÷ the same hours Monday–Saturday.
- **Reading rule.** A primary interval above 1, with checks 2 and 3 near 1, would mean that
  lifting the limit raised Sunday walking, so trading hours set part of the dip.
- **Expectation.** Primary 1.02–1.12. Check 1 +1 to +5 points. Checks 2 and 3 0.97–1.03.

## Primary result

| 2012 suspension Sundays against the same weeks of other years | Ratio | 95% interval |
|---|---:|---:|
| **Sunday ÷ Monday–Saturday mean** | **0.927** | **0.883–0.972** |

| Check | Estimate | 95% interval |
|---|---:|---:|
| 1. Sunday share outside 10:00–17:59, difference | +0.19 points | −0.49 to +1.18 |
| 2. Placebo, Saturday ÷ Monday–Friday mean | 0.982 | 0.940–1.027 |
| 3. Placebo, Sundays with the limit in force in 2012 | 0.948 | 0.889–0.995 |
| 4. Sunday 10:00–17:59 ÷ the same hours Monday–Saturday | 0.911 | 0.871–0.956 |

The primary figure is below the expected range, and below 1. Sundays in the suspension carried
a smaller share of the week than the same Sundays in other years, not a larger one. No more of
the Sunday's walkers came outside 10:00–17:59. Placebo 3 failed its expected range: 2012
Sundays were also low outside the suspension, with the limit in force. So by the rule set
before running, lifting the limit is not shown to have raised Sunday walking. The low 2012
Sunday comes from something other than the suspension.

## Checks after the primary result

Added after the primary result. Not set before running.

- **Against 2012's own Sundays.** The primary ratio over the placebo-3 ratio is
  0.927 / 0.948 = 0.978, a point figure with no interval. Inside 2012, the suspension Sundays
  were no higher against the week than the Sundays around them.

## Defects noticed

- **Permission, not opening.** Which Leeds shops opened longer is not recorded. If few did,
  no change is expected.
- **One summer.** Seven exposed weeks in a single year, so anything else peculiar to summer
  2012, the Games among it, is in the contrast. Placebo 3 shows 2012 Sundays were unusual
  apart from the suspension.
- **Totals, not hours open.** A longer opening could move walkers within the day without
  adding any, which check 1 would show. It did not.
