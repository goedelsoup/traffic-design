---
name: "Leeds City Council — Leeds city centre footfall data (hourly camera counts), 2008–2026, by hour across the autumn and spring clock changes"
description: "Weekday footfall in the hour that turns dark at the autumn clock change, against hours that stay light and hours that stay dark, over 17 changes at up to 16 city-centre counters; a ratio of ratios set before running, with the spring change as its mirror."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://datamillnorth.org/dataset/leeds-city-centre-footfall-data
    description: "Data Mill North, Leeds City Council, \"Leeds city centre footfall data\"; every CSV resource listed was downloaded, 579 files"
  - kind: url
    value: https://ckan.publishing.service.gov.uk/api/3/action/package_show?id=leeds-city-centre-footfall-data
    description: "the dataset's resource list as read from the government CKAN mirror, 582 resources (sha256 of the listing e2fea011…; of the 579 CSVs concatenated in name order 8d08e23f…)"
---

Leeds City Council, *Leeds city centre footfall data*, open data on Data Mill North,
published under the Open Government Licence. Cameras on the main shopping streets (Briggate,
Albion Street, Commercial Street, the Headrow, Park Row, Dortmund Square) count people walking
past, by hour. The test follows the
[Zürich reading of the clock change](zurich-pedestrian-counts-2015-2025-clock-change.md), at
the hour that matches the
[British casualty reading](dft-stats19-2021-2025-clock-change-pedestrians.md).

## What was read

- **Counts.** Hourly counts per counter, as the total of the in and out counts, unfactored.
  The files come in five layouts over the years: per-counter files for 2008–2014, monthly
  feeds for 2014–2016, and weekly files from 2020. The monthly feeds for 2017 to 2020 hold
  daily totals only, so hourly data cover October 2008 to 2016, with some 2017–2019 weeks, and
  2020 to July 2026. Where a revised weekly file repeats an hour, the revision was kept; 4
  hours differed.
- **Clock.** Hours are local clock time. On the spring change night the 01:00 hour is
  missing or zero in the weekly and monthly feeds.
- **The sun.** Solar elevation at Leeds (53.80° N, 1.55° W) at the centre of each hour, from
  a standard almanac formula, computed before any count was read.
  - Autumn, 17:00–17:59: about +2° to +3° on the weekdays before the change, −8° to −9°
    after.
  - Autumn, 13:00–15:59: light on both sides (15:00 is about +7° after). 19:00–21:59: dark
    on both sides, below −14°.
  - Autumn, 18:00–18:59: −6° before, −17° after; deep twilight to dark.
  - Spring, 19:00–19:59: about −10° before, 0° after.

## Set before running

Written before any count was compared:

- **Units.** Weekday counter-hours, with English bank holidays dropped. A counter-year
  enters only if every switch and control hour is present on every day of both windows.
- **Windows.** The 5 weekdays before the change against the 5 after.
- **Primary.** A Mantel–Haenszel ratio of ratios over counter × year strata: (17:00 after ÷
  before) ÷ (control hours after ÷ before), once against hours that stay light,
  13:00–15:59, and once against hours that stay dark, 19:00–21:59. The 95% interval comes
  from a bootstrap over dates, resampling weekdays within each year and window, 1,000 draws,
  percentile.
- **Checks.**
  1. 5 weekdays before against 10 after.
  2. 10 against 10.
  3. The 18:00 hour.
  4. The spring change at 19:00, against 14:00–16:59 and 21:00–21:59.
  5. The ratio for each year.
  6. Light controls against dark controls.
- **Amendments, before any count was compared.** The spring changes of 2020 and 2021 fall in
  national lockdowns and were dropped. Leeds' autumn half-term often falls in the week just
  before or after the change, so a seventh check sets the second week before (weekdays 13 to
  9 days before) against the second week after (8 to 12 days after).
- **Expectation, from Zürich and Melbourne.** 0.85–0.95 against light, 0.90–1.00 against
  dark.

## Primary result

16 counters, 146 counter-years and 17 autumn changes, 2008–2025 without 2017. 1,514,673
walkers were counted in the switch hour in the 5 weekdays before.

| Comparison | Ratio of ratios | 95% interval |
|---|---:|---:|
| **17:00 hour, against hours that stay light** | **0.790** | **0.772–0.809** |
| **17:00 hour, against hours that stay dark** | **1.007** | **0.913–1.085** |
| 5 before, 10 after: light / dark | 0.828 / 0.956 | 0.807–0.846 / 0.861–1.034 |
| 10 before, 10 after: light / dark | 0.803 / 0.920 | 0.785–0.820 / 0.859–0.979 |
| Second week before against second week after: light / dark | 0.817 / 0.833 | 0.798–0.835 / 0.785–0.895 |
| 18:00 hour: light / dark | 0.836 / 1.039 | 0.801–0.878 / 0.962–1.095 |
| Light controls against dark controls, no switch | 1.256 | |
| Spring 19:00, dark to light, 16 changes: light / dark | 1.091 / 1.065 | 1.047–1.146 / 1.012–1.124 |

Checks used 400 bootstrap draws each.

Against the hours that stay light, the hour that turns dark lost about a fifth of its
walkers, below the range expected, and steadily across windows (0.79–0.83). Against the hours
that stay dark it lost nothing in the week either side. But the two controls themselves
drifted apart by a quarter over the same weeks, so in Leeds the choice of control sets the
answer near the change. With the two weeks nearest the change left out, the controls agree
(0.971) and the switch hour lost 17–18% against either. In spring the hour that turns light
gained 7–9%.

## Checks after the primary result

- **By year**, against light: 2008 0.90, 2009 0.80, 2010 1.03, 2011 0.97, 2012 0.71,
  2013 0.73, 2014 0.71, 2015 0.70, 2016 1.01, 2018 0.80, 2019 0.76, 2020 0.68, 2021 0.89,
  2022 0.81, 2023 0.66, 2024 0.70, 2025 0.66. Against dark, 2008–2023 run 0.67–1.22, and
  2024 and 2025 are 1.54 and 1.51.
- **2024 and 2025.** In the week after the change, walking in the dark controls fell to
  0.54 and 0.60 of the week before, while the light controls rose to 1.17 and 1.34. Both
  weeks after were the last full week of October, where Leeds schools' autumn half-term
  usually falls; term dates were not read. Leaving them out gives 0.808 (0.789–0.826) against light
  and 0.918 (0.869–0.964) against dark.
- **Leaving out each year in turn** gives 0.777–0.800 against light and 0.964–1.027 against
  dark.
- **The weeks clear of the change, by era.** 2008–2016, 9 counters: 0.852 (0.819–0.882)
  against light and 0.805 (0.722–0.906) against dark. 2018–2025, 13 counters: 0.785
  (0.762–0.811) and 0.855 (0.793–0.917).

## Defects noticed

- **The controls move with the calendar.** Weeks like these, likely the half-term, raise
  daytime walking and lower evening walking, and fall on either side of the change from year to year. Only the
  comparison of weeks clear of the change holds both controls together.
- **Shopping streets.** The cameras are on the retail core, where the 17:00 hour holds
  shoppers and workers leaving. Residential and commuter routes are not counted.
- **Counts past a point.** A walker who moves a trip from 17:30 to 16:30 shows as a loss in
  one hour and a gain in another; 16:00 was in no control, and its own sun falls from about
  +10° to 0° across the change.
- **A gap.** No hourly data for most of 2017–2019, and the counters change between eras.
