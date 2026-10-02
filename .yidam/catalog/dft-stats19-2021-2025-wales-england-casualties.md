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

## Defects noticed

- **No exposure.** Neither file holds traffic or walking volumes, so a change in counts is
  not a change in risk per mile or per walk.
- **2021 and 2022 are disturbed years.** The DfT's traffic tables flag 2020–2022 as
  "affected by the coronavirus (COVID-19) pandemic"; see
  [TRA0101 and TRA0104](dft-tra0101-tra0104-vehicle-miles.md). The before period is therefore
  short and not clean.
- **2023 is split.** The Welsh default changed on 17 September 2023, inside the year.
- **Small counts.** Welsh pedestrian deaths are 13 to 20 a year, too few to compare.
- **Region by district code.** Assignment uses the local authority of the collision, which the
  file records; the reader did not check it against coordinates.
