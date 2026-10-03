---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, motorcyclist casualties by month, urban or rural"
description: "Police-recorded motorcyclist casualties in Great Britain, 2021–2025, by calendar month of the collision and by urban or rural area, with those killed, and car occupant casualties for comparison; summer against winter rider deaths standardised for area, speed limit, engine size, rider age and single-vehicle collisions."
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
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-last-5-years.csv
    description: vehicle file, last 5 years, read for the riders' vehicle type and age band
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

## Summer against winter, riders

A later reading took motorcyclist riders only (`casualty_class` 1 "Driver or rider"), joined by
`collision_index` and `vehicle_reference` to the vehicle file's `vehicle_type` (5 "Motorcycle
over 500cc") and `age_band_of_driver` (8 "46 - 55" to 11 "Over 75" counted as 46 and over),
and to the collision's `speed_limit` and `number_of_vehicles`. Summer is June to August,
winter December to February.

| Riders | Winter: killed / casualties | Summer: killed / casualties |
|---|---:|---:|
| All riders | 174 / 14,110 (1.23%) | 667 / 23,325 (2.86%) |
| On a motorcycle over 500cc | 84 / 2,477 | 472 / 7,654 |
| Aged 46 and over | 48 / 2,406 | 290 / 6,059 |
| Rural, 60 mph, over 500cc | 31 / 399 (7.77%) | 237 / 2,449 (9.68%) |

All motorcyclist casualties, riders and passengers, were rural in 3,142 of 14,443 in winter
(21.8%) and 9,108 of 24,223 in summer (37.6%).

The reader computed expected summer rider deaths at winter death shares within strata, adding
one factor at a time. Observed summer deaths are 667 throughout.

| Strata | Expected | Observed / expected | Mantel–Haenszel odds ratio |
|---|---:|---:|---:|
| None | 287.6 | 2.32 | 2.36 |
| Urban or rural | 399.1 | 1.67 | 1.73 |
| + speed limit up to 40 or 50 and over | 414.6 | 1.61 | 1.64 |
| + over 500cc or not | 492.8 | 1.35 | 1.41 |
| + rider 46 and over or not | 488.4 | 1.37 | 1.41 |
| + single vehicle or not | 498.1 | 1.34 | 1.40 |

## Defects noticed

- **No exposure here.** These are counts. Any rate needs traffic from elsewhere, such as the
  monthly indices of [TRA0305](dft-tra0305-traffic-by-month.md), whose urban and rural split
  is the ONS classification; the guide does not say that STATS19's `urban_or_rural_area` uses
  the same boundaries.
- **Month only.** Weather, daylight and holidays all vary with the month and are not
  separated here.
- **Riders and passengers together.** The motorcyclist codes include pillion passengers. The
  summer-and-winter section uses riders only.
- **Death given a casualty.** The standardised comparison is of the share of injured riders
  who died, not of deaths per mile ridden.
- **Reporting.** Injury collisions not reported to the police are missing, and single-vehicle
  motorcycle falls may be reported less often than collisions with another vehicle.
