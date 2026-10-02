---
name: "Department for Transport — road safety open data (STATS19), collision, vehicle and casualty files 2021–2025, pedestrian casualties by striking vehicle type"
description: "Police-recorded personal injury collisions on public roads in Great Britain, 2021–2025; the three files joined to count pedestrian casualties by the type and manoeuvre of the vehicle that struck them and by urban or rural area, for cars, taxis and vans."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: collision file, last 5 years, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-last-5-years.csv
    description: vehicle file, last 5 years, as read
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

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
for the last 5 years. The same release as
[the reversing extract](dft-stats19-2021-2025-reversing-pedestrians.md), which read the
vehicle and casualty files only; this entry adds the collision file.

## What was read

Every row of the three files, and the 2024 code list of the 2025 data guide.

- **Codes, data guide.** `vehicle_type` 8 = "Taxi/Private hire car", 9 = "Car", 19 = "Van /
  Goods 3.5 tonnes mgw or under". `urban_or_rural_area` 1 = "Urban", 2 = "Rural".
  `casualty_severity` 1 = "Fatal". `vehicle_manoeuvre` 1 = "Reversing".
  `pedestrian_location` 6 = "On footway or verge".
- **Join.** Pedestrian casualties (`casualty_class` 3) joined to the vehicle row by
  `collision_index` and `vehicle_reference`, and to the collision row by `collision_index`.
  All 94,398 matched.
- **Counts by the reader, pedestrian casualties 2021–2025, by type of striking vehicle.**

  | | car | taxi or private hire | van, 3.5 t or under |
  |---|---:|---:|---:|
  | all | 69,475 | 3,108 | 7,109 |
  | fatal | 1,243 | 43 | 196 |
  | urban | 60,642 | 2,976 | 5,772 |
  | fatal, urban | 835 | 26 | 132 |
  | vehicle reversing | 4,220 | 257 | 890 |
  | on footway or verge | 7,198 | 240 | 1,280 |
  | on footway or verge, vehicle reversing | 1,006 | 43 | 203 |

  The remaining 14,706 were struck by other vehicle types. Van-struck casualties by year,
  2021 to 2025: 1,347, 1,427, 1,429, 1,392, 1,514.

## Defects noticed

- **No exposure.** The files hold no vehicle miles. Any rate needs vehicle miles
  from elsewhere, which do not separate taxis from cars; see
  [TRA0101 and TRA0104](dft-tra0101-tra0104-vehicle-miles.md).
- **One vehicle per casualty.** Each casualty row carries a single `vehicle_reference`, so a
  pedestrian in a multi-vehicle collision is counted against one vehicle only.
- **The join is the reader's reading.** As in the reversing extract, that `vehicle_reference`
  on a pedestrian casualty names the striking vehicle is the usual reading of STATS19, not a
  quoted sentence.
- **Severity recording changed.** Only fatal and total counts are used here, which the change
  to injury-based severity reporting does not alter.
