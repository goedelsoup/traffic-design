---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, motorcyclist casualties by month, urban or rural"
description: "Police-recorded motorcyclist casualties in Great Britain, 2021–2025, by calendar month of the collision and by urban or rural area, with those killed, and car occupant casualties for comparison."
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
[pedestrian casualties by vehicle manoeuvre](dft-stats19-2021-2025-reversing-pedestrians.md),
whose scope statement ("personal injury collisions on public roads that are reported to the
police") applies here too.

## What was read

Every casualty row's `casualty_type` and `casualty_severity`, joined by `collision_index` to
the collision's `date` (month taken from it) and `urban_or_rural_area`. Counts are this
catalog's own tally.

Code labels, from the data guide, sheet `2024_code_list`: motorcyclists are `casualty_type`
2 "Motorcycle 50cc and under rider or passenger", 3 "Motorcycle 125cc and under rider or
passenger", 4 "Motorcycle over 125cc and up to 500cc rider or  passenger" (double space in
the guide), 5 "Motorcycle over 500cc rider or passenger", 97 "Motorcycle - unknown cc rider or
passenger" and 23 "Electric motorcycle rider or passenger" (the guide also gives code 23 to
"Personal Powered Transporter"); 9 "Car occupant". `casualty_severity` 1 "Fatal".
`urban_or_rural_area` 1 "Urban", 2 "Rural".

## Casualties by month

| Month | Motorcyclists, rural | killed | Motorcyclists, urban | killed | Motorcyclists, all | killed | Car occupants, rural | Car occupants, urban |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| January | 1,050 | 35 | 3,782 | 22 | 4,832 | 57 | 13,487 | 14,279 |
| February | 1,064 | 31 | 3,651 | 21 | 4,715 | 52 | 11,469 | 12,741 |
| March | 1,638 | 73 | 4,470 | 37 | 6,108 | 110 | 12,167 | 14,308 |
| April | 2,399 | 121 | 4,629 | 49 | 7,029 | 170 | 12,913 | 14,271 |
| May | 2,789 | 136 | 5,199 | 39 | 7,989 | 175 | 14,290 | 15,836 |
| June | 3,097 | 163 | 5,254 | 53 | 8,351 | 216 | 14,832 | 15,647 |
| July | 2,852 | 169 | 4,992 | 51 | 7,844 | 220 | 15,258 | 15,629 |
| August | 3,159 | 187 | 4,869 | 62 | 8,028 | 249 | 15,319 | 14,554 |
| September | 2,570 | 126 | 5,087 | 39 | 7,657 | 165 | 14,079 | 14,973 |
| October | 2,047 | 93 | 5,189 | 46 | 7,237 | 139 | 14,754 | 15,684 |
| November | 1,534 | 50 | 4,945 | 23 | 6,480 | 73 | 14,880 | 16,191 |
| December | 1,028 | 49 | 3,868 | 26 | 4,896 | 75 | 14,705 | 15,086 |
| Total | 25,227 | 1,233 | 55,935 | 468 | 81,166 | 1,701 | 168,153 | 179,199 |

The "all" column includes a few casualties whose collision was not coded urban or rural.

## Defects noticed

- **No exposure here.** These are counts. Any rate needs traffic from elsewhere, such as the
  monthly indices of [TRA0305](dft-tra0305-traffic-by-month.md), whose urban and rural split
  is the ONS classification; the guide does not say that STATS19's `urban_or_rural_area` uses
  the same boundaries.
- **Month only.** Weather, daylight and holidays all vary with the month and are not
  separated here.
- **Riders and passengers together.** The motorcyclist codes include pillion passengers.
- **Reporting.** Injury collisions not reported to the police are missing, and single-vehicle
  motorcycle falls may be reported less often than collisions with another vehicle.
