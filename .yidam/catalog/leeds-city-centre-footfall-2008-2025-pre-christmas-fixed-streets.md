---
name: "Leeds City Council — Leeds city centre footfall data (hourly camera counts), 2008–2025, the pre-Christmas rise on five fixed streets across the 2019 change of cameras"
description: "The weekday rise from 14 October–24 November to 9–23 December on the five streets the council maps from its old cameras to its current ones, 2008–2011 against 2021–2025; an era contrast set before running, with Saturdays, the old cameras alone, and one counter named through the change as checks."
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
published under the Open Government Licence, read a fifth time. The
[clock-change reading](leeds-city-centre-footfall-2008-2025-clock-change.md) describes the
files. The windows, estimator and bootstrap are those of the
[pre-Christmas reading](leeds-city-centre-footfall-2008-2025-pre-christmas.md), which found
that the weekday rise fell across years in which the counters changed.

## What was read

- **Counts.** Daily totals per counter, the sum of the hourly in and out counts. A day is
  complete with all 24 hours present and a total above zero.
- **The change of cameras.** Read for coverage before any rise was computed. The 8 current
  names begin on 30 December 2019. The old cameras run to 31 December 2019. The two sets do
  not overlap in time. Commercial Street at Sharps has one name from 2015 to 2025.
- **The council's mapping.** In October–December 2021, five old names are fixed multiples of
  current ones, hour by hour:
  - Albion Street South is 0.5 × Albion Street at Bond Street;
  - Briggate is 0.8 × Briggate M&S;
  - Briggate at McDonalds is about 0.41 × Briggate at Swan Street;
  - Dortmund Square is Headrow at Broadgate;
  - Headrow is Headrow at Lands Lane.

  In 2019 no such fixed ratio holds between any two names. These are read here as the
  council's own mapping of each old site to its successor on the same street. That reading is
  an inference: the files do not say so.
- **Calendar.** English bank holidays from the Python `holidays` package.

## Set before running

Written after the coverage was read and before any rise on these streets was computed.

- **Streets.** The five mapped streets: the old names in 2008–2019, their successors in
  2021–2025.
- **Windows and estimator.** As in the pre-Christmas reading: weekdays, 9–23 December against
  14 October–24 November, bank holidays dropped, a Mantel–Haenszel rate ratio over
  counter × year strata, with at least 20 baseline and 8 pre-Christmas weekdays. A ratio
  within one counter-year cancels a camera's scale, so a change of camera can move the rise
  only by changing which pavement is counted.
- **Primary.** The rise in 2008–2011 against 2021–2025, as the ratio of the two. Its 95%
  interval comes from a bootstrap over dates within year and window, run on both eras, 1,000
  draws.
- **Checks.**
  1. Saturdays.
  2. The old names alone, 2008–2011 against 2016, 2018 and 2019, with no change of camera.
  3. Commercial Street at Sharps alone, 2015–2019 against 2021–2025.
  4. In 2021–2025, the three current counters outside the mapping (Albion Street at
     McDonalds, Park Row, Commercial Street at Sharps) against the five successors.
- **Reading rule.** If the era ratio is at most 0.90 with its interval below 1, the fall is
  on the same streets. If its interval holds 1, the change of counters could account for it.
- **Expectation.** The fall holds on fixed streets, with an era ratio of about 0.80–0.90.

## Primary result

| Five mapped streets, weekdays | Rise | 95% interval |
|---|---:|---:|
| 2008–2011 | 1.468 | 1.392–1.555 |
| 2021–2025 | 1.128 | 1.083–1.175 |
| **Late against early** | **0.768** | **0.718–0.826** |

On the same five streets, the weekday rise before Christmas fell from about half to about an
eighth. By the rule set before running, the fall is on the same streets. It is a little
larger than expected.

## Checks after the primary result

| Check | Early | Late | Late against early |
|---|---:|---:|---:|
| Saturdays, five streets, 2008–11 / 2021–25 | 1.190 | 1.032 | 0.867 (0.792–0.951) |
| Old names alone, 2008–11 / 2016–19 | 1.468 | 1.183 | 0.806 (0.750–0.868) |
| Commercial Street at Sharps, 2015–19 / 2021–25 | 1.521 | 1.260 | 0.828 (0.767–0.884) |
| 2021–25: five successors / three others | 1.128 | 1.075 | 0.953 (0.900–1.016) |

Checks used 400 bootstrap draws each.

**By year, five streets, weekdays:** 2008 1.594, 2009 1.503, 2010 1.364, 2011 1.379,
2012 1.286, 2013 1.289, 2014 1.145, 2015 1.227, 2016 1.194, 2018 1.184, 2019 1.167,
2021 1.048, 2022 1.133, 2023 1.270, 2024 1.096, 2025 1.102. Most of the fall came by 2014, on
the old cameras.

## Defects noticed

- **The mapping is inferred.** The council does not publish which camera replaced which.
  Fixed hourly multiples in 2021 suggest it, but a successor may stand some metres from the
  old site.
- **One counter through the change.** Commercial Street at Sharps keeps its name. Whether its
  camera was replaced in 2019 is not in the data.
- **No reasons in the data.** Shop hours, online sales, rents, closures and the Christmas
  markets are not recorded.
- **Shopping streets only**, in one city.
