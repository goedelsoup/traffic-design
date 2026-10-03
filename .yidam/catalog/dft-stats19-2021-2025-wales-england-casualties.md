---
name: "Department for Transport — road safety open data (STATS19), collision and casualty files 2021–2025, Wales and England by year and speed limit"
description: "Police-recorded personal injury collisions on public roads in Great Britain, 2021–2025; casualties in Wales and in England, all road users and pedestrians, counted by year, posted speed limit and severity, to set beside the Welsh 20 mph default of 17 September 2023."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: collision file, last 5 years, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-last-5-years.csv
    description: casualty file, last 5 years, as read
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision and casualty files for the
last 5 years; the same release as
[pedestrians by vehicle type](dft-stats19-2021-2025-pedestrians-by-vehicle-type.md).

## What was read

Every row of both files, and the `local_authority_ons_district` and `police_force` code
lists of the 2025 data guide. Each casualty was joined to its collision by `collision_index`.
A collision was assigned to Wales or England by the first letter of
`local_authority_ons_district`, W or E; that is the reader's method. In the guide the 22 W
codes are Welsh authorities, from W06000001 "Isle of Anglesey" to W06000024 "Merthyr
Tydfil". All but one of the collisions so assigned to Wales were recorded by police forces
60 "North Wales", 61 "Gwent", 62 "South Wales" and 63 "Dyfed-Powys"; the one other was force
53, "Gloucestershire".

- **Counts by the reader, casualties by collision year.** Severity code 1 is "Fatal";
  `casualty_class` 3 is "Pedestrian".

  | | 2021 | 2022 | 2023 | 2024 | 2025 |
  |---|---:|---:|---:|---:|---:|
  | Wales, all casualties | 4,363 | 4,445 | 4,344 | 4,001 | 4,078 |
  | Wales, on 20 mph roads | 117 | 239 | 566 | 1,305 | 1,392 |
  | Wales, on 30 mph roads | 2,148 | 2,102 | 1,637 | 484 | 428 |
  | Wales, pedestrians | 518 | 570 | 559 | 470 | 453 |
  | Wales, pedestrians on 20 mph roads | 31 | 73 | 162 | 353 | 346 |
  | Wales, pedestrians on 30 mph roads | 424 | 440 | 331 | 62 | 57 |
  | Wales, pedestrians killed | 15 | 20 | 18 | 13 | 13 |
  | England, all casualties | 118,740 | 125,424 | 122,832 | 118,546 | 118,270 |
  | England, pedestrians | 15,366 | 17,846 | 17,760 | 17,809 | 18,657 |
  | England, pedestrians killed | 309 | 332 | 340 | 352 | 324 |

## By speed limit, years from October

A later reading added each collision's `speed_limit`, split into 20 and 30 mph ("low") and 40
mph and over ("high"); other codes were left out. Years run October to September, so that the
change of 17 September 2023 falls between them. Before is the mean of October 2021–September
2022 and October 2022–August 2023, the second scaled by 12/11; September 2023 is left out.
Casualties a year:

| | Before (a year) | Oct 2023–Sep 2024 | ratio | Oct 2024–Sep 2025 | ratio |
|---|---:|---:|---:|---:|---:|
| Wales, low, all casualties | 2,325 | 1,816 | 0.781 | 1,807 | 0.777 |
| Wales, high, all casualties | 2,128 | 2,205 | 1.036 | 2,226 | 1.046 |
| England, low, all casualties | 82,655 | 78,133 | 0.945 | 77,755 | 0.941 |
| England, high, all casualties | 42,306 | 41,115 | 0.972 | 40,491 | 0.957 |
| Wales, low, pedestrians | 520 | 407 | 0.783 | 398 | 0.766 |
| Wales, high, pedestrians | 60 | 58 | 0.969 | 53 | 0.885 |
| England, low, pedestrians | 16,471 | 16,615 | 1.009 | 17,021 | 1.033 |
| England, high, pedestrians | 1,291 | 1,221 | 0.946 | 1,167 | 0.904 |

The reader's ratios of ratios, with approximate 95% intervals that treat each count as Poisson
(log scale, before counts summed over both years):

| | Year 1 | Year 2 |
|---|---|---|
| All casualties, Wales low over England low | 0.83 (0.78–0.87) | 0.83 (0.78–0.87) |
| All casualties, the same over high roads in each country | 0.78 (0.72–0.84) | 0.76 (0.70–0.82) |
| Pedestrians, Wales low over England low | 0.78 (0.69–0.87) | 0.74 (0.66–0.83) |
| Pedestrians, the same over high roads | 0.76 (0.54–1.07) | 0.76 (0.53–1.08) |

English roads of 20 and 30 mph include English 20 mph zones and limits; the speed of traffic
on any of these roads is not in the files.

## Defects noticed

- **No exposure.** Neither file holds traffic or walking volumes, so a change in counts is
  not a change in risk per mile or per walk.
- **2021 and 2022 are disturbed years.** The DfT's traffic tables flag 2020–2022 as
  "affected by the coronavirus (COVID-19) pandemic"; see
  [TRA0101 and TRA0104](dft-tra0101-tra0104-vehicle-miles.md). The before period is therefore
  short and not clean.
- **2023 is split.** The Welsh default changed on 17 September 2023, inside the year.
- **Small counts.** Welsh pedestrian deaths are 13 to 20 a year, too few to compare.
- **Intervals ignore overdispersion.** Poisson intervals are too narrow if counts vary more
  than chance from year to year.
- **Region by district code.** Assignment uses the local authority of the collision, which the
  file records; the reader did not check it against coordinates.
