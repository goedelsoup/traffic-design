---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, motorcyclist casualties by month, urban or rural"
description: "Police-recorded motorcyclist casualties in Great Britain, 2021–2025, by calendar month of the collision and by urban or rural area, with those killed, and car occupant casualties for comparison; summer against winter rider deaths standardised for area, speed limit, engine size, rider age and single-vehicle collisions; riders and car drivers hurt and killed, urban and rural, for rates per vehicle mile."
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

A further reading added, one at a time, a factor to the strata urban or rural × speed limit
× over 500cc, from the collision's `road_surface_conditions` (1 "Dry"), `weather_conditions`
(1 "Fine no high winds", 4 "Fine + high winds"), `light_conditions` (1 "Daylight") and
`day_of_week` (1 "Sunday", 7 "Saturday"), and the rider's vehicle row:
`journey_purpose_of_driver` (9 "Personal business or leisure"; 1 "Journey as part of work"
and 2 "Commuting to or from work"; else unknown), `driver_distance_banding` (4 and 5, over
20 km from home postcode; 1–3, 20 km or less; else unknown; "field introduced in 2023"),
`vehicle_leaving_carriageway` (any code but 0 "Did not leave carriageway" and 9 unknown) and
`sex_of_driver` (1 male). Observed summer deaths 667 throughout.

| Factor added to urban or rural × limit × over 500cc | Expected | Observed / expected | Mantel–Haenszel odds ratio |
|---|---:|---:|---:|
| (none) | 492.8 | 1.35 | 1.41 |
| Dry surface | 486.9 | 1.37 | 1.35 |
| Fine weather | 498.4 | 1.34 | 1.36 |
| Daylight | 383.7 | 1.74 | 1.81 |
| Journey purpose | 515.0 | 1.30 | 1.34 |
| Distance from home | 483.3 | 1.38 | 1.41 |
| Weekend | 502.3 | 1.33 | 1.40 |
| Left the carriageway | 507.6 | 1.31 | 1.33 |
| Male rider | 494.9 | 1.35 | 1.40 |
| Dry + daylight + purpose + distance + weekend | 407.9 (658 observed) | 1.61 | 1.64 |
| … + left the carriageway | 426.2 (638 observed) | 1.50 | 1.51 |

Rider deaths per casualty, summer against winter: daylight 571 of 20,388 (2.80%) against 70
of 7,192 (0.97%); darkness 96 of 2,937 (3.27%) against 104 of 6,918 (1.50%); dry 625 of
20,373 (3.07%) against 91 of 7,812 (1.16%). Purpose was unknown for 14,796 of 23,325 summer
riders and distance for 15,235; where known, the remainder was 1.50 with purpose held (135
observed, 90.2 expected) and 1.56 with distance held (251, 160.9).

A third reading (2026-10-04) added, one at a time, a factor from the rider's vehicle row to
the same strata: `vehicle_manoeuvre` grouped as overtaking (13–15), turning or U-turn (6–10),
going ahead (19), unknown (99, −1) and other; overtaking or not; `junction_detail` 0 "Not at
or within 20 metres of junction" against any junction, and missing; a pillion passenger on
the bike (a `casualty_class` 2 motorcyclist on the same vehicle); `first_point_of_impact`
(0 "Did not impact", 1 "Front", 2 "Back", 3 "Offside", 4 "Nearside", 9 "unknown (self
reported)", −1 missing); `skidding_and_overturning` 1, 2 or 5; and
`hit_object_off_carriageway` other than 0 "None" and −1. For 2021–2023 only,
`vehicle_manoeuvre_historic` 16 "Going ahead left-hand bend" and 17 "Going ahead right-hand
bend" against 18 "Going ahead other"; that split does not exist in the 2024 specification.

| Factor added to urban or rural × limit × over 500cc | Expected | Observed / expected | Mantel–Haenszel odds ratio |
|---|---:|---:|---:|
| Manoeuvre group | 506.4 | 1.32 | 1.38 (1.16–1.64) |
| Overtaking | 493.1 | 1.35 | 1.41 (1.18–1.68) |
| Junction | 493.4 | 1.35 | 1.40 (1.17–1.66) |
| Pillion | 502.6 | 1.33 | 1.39 (1.17–1.66) |
| First point of impact | 531.9 | 1.25 | 1.31 (1.10–1.56) |
| … excluding impact 9 and −1 | 529.2 | 1.26 | 1.32 (1.11–1.58) |
| Skidded or overturned | 498.7 | 1.34 | 1.40 (1.18–1.67) |
| Hit an object off the carriageway | 502.0 | 1.33 | 1.39 (1.17–1.65) |
| 2021–2023: (none) | 281.7 (370 observed) | 1.31 | 1.32 (1.05–1.66) |
| 2021–2023: bend | 298.3 | 1.24 | 1.29 (1.02–1.63) |
| 2021–2023: bend × manoeuvre group | 302.4 | 1.22 | 1.27 (1.00–1.60) |

Front impact: summer 545 killed of 13,184 riders (4.13%), 56.5% of riders; winter 134 of
7,375 (1.82%), 52.3%. Overtaking: summer 2,768 (11.9%), 82 killed; winter 1,325 (9.4%), 17
killed. Going ahead on a bend, 2021–2023: summer 1,475 of 14,465 riders (10.2%), 98 killed;
winter 455 of 8,486 (5.4%), 16 killed.

## Riders and car drivers, for rates per mile

A third reading counted riders and drivers only (`casualty_class` 1), 2021–2025: motorcycle
riders under `casualty_type` 2, 3, 4, 5 and 97, and car and taxi drivers under 9 "Car
occupant" and 8 "Taxi/Private hire car occupant". Code 23 was left out. The 2024 code list
gives it to "Personal Powered Transporter" as well as to electric motorcycles, and its yearly
count rose from 181 in 2021 to 481 in 2025. Collisions were split as in the
[TRA0104](dft-tra0101-tra0104-vehicle-miles.md) mileage: urban means `urban_or_rural_area` 1
and `first_road_class` not 1 "Motorway" or 2 "A(M)"; everything else, including the few not
coded urban or rural, is counted with rural and motorway.

| Drivers or riders | All: hurt / killed | Urban: hurt / killed | Rural and motorway: hurt / killed |
|---|---:|---:|---:|
| Motorcycle riders | 77,234 / 1,622 | 53,010 / 415 | 24,224 / 1,207 |
| Car and taxi drivers | 247,694 / 2,435 | 126,608 / 467 | 121,086 / 1,968 |

Killed or seriously injured: riders 25,954, car and taxi drivers 35,177.

Divided by the reader by TRA0101 and TRA0104 miles for 2021–2025 (motorcycles 14.2, 7.8 and
6.1 billion; cars and taxis 1,235.2, 453.3 and 781.8 billion), riders killed per billion
vehicle miles are 114.2 on all roads, 53.2 urban and 197.9 rural and motorway. Car and taxi
drivers: 1.97, 1.03 and 2.52. The rider-to-driver ratio is about 58 for deaths and 27 for all
casualties on all roads; 52 and 24 urban; 79 and 26 rural and motorway.

## Small motorcycles by journey purpose

A later reading took every vehicle row with `vehicle_type` 2 "Motorcycle 50cc and under" or
3 "Motorcycle 125cc and under", 49,803, by `journey_purpose_of_driver` (2024 specification):
6 "Not known or not requested" 27,809; 1 "Journey as part of work" 10,786; 2 "Commuting to or
from work" 7,675; 9 "Personal business or leisure" 2,782; missing 438; 7 "Education and
educational escort" 313. Of the 10,786 at work, 7,735 (72%) were recorded by `police_force`
1 "Metropolitan Police". Shares, work against commuting against leisure:

| Feature of the collision or rider | Work | Commuting | Leisure |
|---|---:|---:|---:|
| `junction_control` 2 "Auto traffic signal" | 1,581 (14.7%) | 863 (11.2%) | 205 (7.4%) |
| Time 19:00–23:59 | 2,759 (25.6%) | 1,258 (16.4%) | 734 (26.4%) |
| Friday, Saturday or Sunday | 4,609 (42.7%) | 2,597 (33.8%) | 1,252 (45.0%) |
| `age_band_of_driver` 16–20 or 21–25 | 2,918 (27.1%) | 3,087 (40.2%) | 1,657 (59.6%) |
| Urban | 10,063 (93.3%) | 5,875 (76.5%) | 1,765 (63.4%) |
| Only vehicle in the collision | 918 (8.5%) | 1,221 (15.9%) | 593 (21.3%) |
| Overtaking (13, 14, 15) | 901 (8.4%) | 791 (10.3%) | 282 (10.1%) |
| Rider casualty killed or serious | 1,247 of 10,375 (12.0%) | 1,756 of 7,427 (23.6%) | 965 of 2,653 (36.4%) |

Computed here (Woolf intervals; Mantel–Haenszel across Metropolitan Police or not, urban or
rural, and speed limit), work against commuting: at a signal 1.06 (0.97–1.17); 19:00–23:59
1.56 (1.45–1.69); rider killed or serious 0.70 (0.64–0.76). Work against leisure: at a
signal 1.25 (1.06–1.49); evening 0.83 (0.74–0.93); killed or serious 0.53 (0.47–0.59).
Without the force stratum, work against commuting at a signal is 1.15 (1.05–1.26).

## Defects noticed

- **Purpose is mostly unknown, and "at work" is not "delivering".** 56% of small motorcycles
  have purpose 6 or missing, and the work code covers any paid journey, couriers and
  delivery among them but not singled out. Whether an app-based delivery rider between jobs
  is coded work is not stated in the guide.
- **No exposure here.** These are counts. Any rate needs traffic from elsewhere, such as the
  monthly indices of [TRA0305](dft-tra0305-traffic-by-month.md), whose urban and rural split
  is the ONS classification; the guide does not say that STATS19's `urban_or_rural_area` uses
  the same boundaries.
- **Month only.** Weather, daylight and holidays all vary with the month and are not
  separated here.
- **Riders and passengers together.** The motorcyclist codes include pillion passengers. The
  summer-and-winter section uses riders only.
- **Per vehicle mile, not per trip or per hour.** A rider and a driver count once per
  vehicle mile; passengers are left out of both sides. Motorcycle mileage is a small sample in
  the traffic survey, and its urban and rural cells are rounded to 0.1 billion (see the
  TRA catalog).
- **Death given a casualty.** The standardised comparison is of the share of injured riders
  who died, not of deaths per mile ridden.
- **Reporting.** Injury collisions not reported to the police are missing, and single-vehicle
  motorcycle falls may be reported less often than collisions with another vehicle.
