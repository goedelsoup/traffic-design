---
name: "Department for Transport — road safety open data (STATS19), long-run collision file, casualties in Edinburgh, Glasgow and the rest of Scotland, 2010–2025"
description: "Police-recorded injury collisions; casualties by council and year, to set Edinburgh's 2016–2018 change to 20 mph limits beside the rest of Scotland. Against 2013–15, Edinburgh's 2018–19 casualties fell to 0.92 of the change elsewhere and 0.87 of Glasgow's."
type: dataset
obtained: true
retrieved: 2026-12-27
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-1979-latest-published-year.csv
    description: "collision file, 1979 to latest year; rows for Scottish council codes from 2010 were kept"
  - kind: url
    value: https://www.transport.gov.scot/publication/reported-road-casualties-scotland-2023/table-37-reported-casualties-by-police-force-area-council-and-severity/
    description: "Transport Scotland's Table 37, used to check the counts"
---

Department for Transport, *Road safety open data*.

## What was read

The 108,075 collisions of 2010–2025 with a Scottish council code. Casualties are the sum of
`number_of_casualties`, by year and `local_authority_ons_district`. The counts and ratios are the
reader's.

| Casualties | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Edinburgh | 1,369 | 1,471 | 1,323 | 1,348 | 1,083 | 940 | 877 | 506 | 576 | 615 | 552 | 610 | 593 |
| Glasgow | 1,330 | 1,565 | 1,524 | 1,569 | 1,330 | 1,138 | 1,067 | 716 | 697 | 770 | 728 | 805 | 738 |
| Rest of Scotland | 8,792 | 8,204 | 8,103 | 7,966 | 7,014 | 6,316 | 5,646 | 3,770 | 3,833 | 4,226 | 4,521 | 4,310 | 4,204 |

**Check.** Edinburgh averages 1,233 for 2014–18 here and 1,234 in Table 37. It averages 625 for
2019–23 here and 631 there.

**Ratios of ratios.** Each is Edinburgh's change from the 2013–15 mean over the comparison's change.
Intervals are 95%, with Poisson variance raised by half for casualties that share a collision.

| Edinburgh against | 2010–12 | 2018–19 | 2021–22 | 2023–25 |
|---|---|---|---|---|
| Rest of Scotland, all roads | 0.84 (0.80–0.89) | 0.92 (0.85–0.98) | 0.89 (0.82–0.97) | 0.81 (0.75–0.87) |
| Glasgow, all roads | 0.90 (0.83–0.96) | 0.87 (0.80–0.96) | 0.86 (0.77–0.96) | 0.82 (0.75–0.90) |
| Rest of Scotland, 20 and 30 mph roads | 0.88 (0.83–0.94) | 0.95 (0.87–1.03) | 0.99 (0.90–1.10) | 0.89 (0.81–0.97) |
| Glasgow, 20 and 30 mph roads | 0.95 (0.87–1.03) | 0.86 (0.77–0.95) | 0.85 (0.75–0.96) | 0.78 (0.70–0.86) |

**The same sum for other councils.** Ten councils, Glasgow and Edinburgh among them, had at least 150 casualties a year on 20 and 30 mph
roads in 2013–15. Set against all other councils, Edinburgh's 2018–19 ratio was 0.92, the third
lowest. Aberdeen City's was 0.68. The ten ran from 0.68 to 1.16.

## Defects

- **The trends were not parallel before.** From 2010–12 to 2013–15 casualties fell elsewhere and
  barely moved in Edinburgh, so the 2010–12 column is not 1.
- **The intervals are too narrow** for comparing councils, as the spread among the ten shows.
- **No exposure.** The file holds no traffic, walking or cycling volumes.
- **Other councils were not untreated.** Glasgow and others had some 20 mph limits.
