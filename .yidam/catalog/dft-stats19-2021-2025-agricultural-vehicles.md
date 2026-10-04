---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, collisions involving an agricultural vehicle"
description: "Police-recorded injury collisions in Great Britain, 2021–2025, in which at least one vehicle was coded 'Agricultural vehicle': counts by year, urban or rural, speed limit, month, light and severity against all collisions; the agricultural vehicle's manoeuvre, impact point and towing; collisions where it was turning right while another vehicle overtook; casualties by road user type."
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
for the last 5 years; the same release as
[pedestrian casualties by vehicle manoeuvre](dft-stats19-2021-2025-reversing-pedestrians.md),
whose scope statement ("personal injury collisions on public roads that are reported to the
police") applies here too.

## What was read

Every vehicle row's `vehicle_type`, `vehicle_manoeuvre`, `first_point_of_impact` and
`towing_and_articulation`; the collision's `collision_year`, `urban_or_rural_area`,
`speed_limit`, `date`, `light_conditions` and `collision_severity`; every casualty row's
`casualty_type` and `casualty_severity`, joined by `collision_index`. A collision is counted
here if any of its vehicles has `vehicle_type` 17. Counts are this catalog's own tally.

Code labels, from the data guide, sheet `2024_code_list`:
- `vehicle_type` 17 "Agricultural vehicle"; 9 "Car"; 5 "Motorcycle over 500cc".
- `casualty_type` 17 "Agricultural vehicle occupant"; 9 "Car occupant"; motorcyclists here
  are types 2, 3, 4, 5, 97 and 23. The guide gives code 23 twice, as "Electric motorcycle
  rider or passenger" and "Personal Powered Transporter"; one casualty in these collisions
  carried it.
- `vehicle_manoeuvre` 19 "Going ahead"; 9 "Turning right"; 13 "Over taking moving vehicle on
  its offside".
- `first_point_of_impact` 1 "Front"; 2 "Back"; 3 "Offside"; 4 "Nearside"; 0 "Did not
  impact".
- `towing_and_articulation` 4 "Single trailer"; 5 "Other tow".
- `light_conditions` 6 "Darkness - no lighting".

## Collisions

1,917 collisions involved an agricultural vehicle, out of 513,801 in the files.

| | Agricultural vehicle involved | All collisions |
|---|---:|---:|
| Collisions | 1,917 | 513,801 |
| Rural | 1,660 | 168,429 |
| Urban | 257 | 345,314 |
| Fatal | 88 | 7,553 |
| Serious | 586 | 116,813 |
| Speed limit 60 mph | 1,024 | 62,703 |
| Speed limit 30 mph | 427 | 267,325 |
| Darkness, no lighting | 208 | 27,438 |
| One vehicle | 197 | 150,641 |

By year, 2021–2025: 414, 401, 346, 400, 356. By month, January to December: 94, 85, 134,
135, 175, 202, 210, 242, 209, 180, 139, 112. All collisions by month, for comparison: 39,815,
35,179, 40,094, 40,107, 45,204, 46,511, 45,204, 42,591, 45,083, 45,870, 46,835, 41,308.
Fatal collisions by speed limit: 60 mph 60, 50 mph 9, 40 mph 9, 30 mph 7, 70 mph 3.

## The agricultural vehicle

1,937 agricultural vehicles were involved. Manoeuvre: going ahead 1,067, turning right 339,
parked 78, turning left 75, slowing or stopping 73, moving off 70, missing 44, reversing 39,
overtaking a moving vehicle 28. First point of impact: front 635, offside 515, back 324, did
not impact 246, nearside 186. Towing: none 1,096, single trailer 620, other tow 158,
articulated 29.

Across all 937,265 vehicles in the files, 80,521 were turning right and 16,899 overtaking a
moving vehicle on its offside.

## Turning right while another vehicle overtook

339 collisions had an agricultural vehicle turning right; 13 were fatal. In 144 of them
another vehicle was overtaking a moving vehicle on its offside; 9 of those were fatal. The
overtaking vehicles: car 79, motorcycle over 500cc 40, van 9, motorcycle 125cc and under 7,
motorcycle over 125cc up to 500cc 5, motorcycle 50cc and under 1, other 5. The agricultural vehicle's first point of impact
in those 144: offside 105, front 18, did not impact 10, back 10, nearside 2. Speed limit: 60
mph 104, 50 mph 22, 40 mph 9, 30 mph 8, 20 mph 1. Those 144 collisions had 190 casualties, 9
killed; 55 were motorcyclists, 8 of them killed.

## Turning right while a motorcycle overtook (read later)

Counted from the same files. A collision is counted if any vehicle had `vehicle_manoeuvre` 9
(turning right) and a motorcycle (`vehicle_type` 2, 3, 4, 5, 23 or 97) had manoeuvre 13
(overtaking a moving vehicle on its offside). `day_of_week` 1 is "Sunday" and 7 "Saturday".

| | All such collisions | 60 mph limit | Agricultural vehicle turning |
|---|---:|---:|---:|
| Collisions | 2,571 | 391 | 52 |
| Fatal | 57 | 32 | 8 |
| Casualties | 2,881 | 459 | 57 |
| Killed | 57 | 32 | 8 |
| Motorcyclist casualties | 2,618 | 415 | 55 |
| Motorcyclists killed | 56 | 32 | 8 |

Rural 811 of the 2,571. Of the 52 with an agricultural vehicle turning, 36 were at 60 mph,
and all 8 fatal ones were; the 36 had 39 casualties, 8 killed, 38 of them motorcyclists. The
turning vehicles in the 391 at 60 mph: car 281, van or goods up to 3.5 t 52, agricultural
vehicle 36, goods 7.5 t and over 6, pedal cycle 4, goods 3.5–7.5 t 4 (vehicles, not
collisions).

The 52 by month, January to December: 1, 4, 4, 9, 7, 4, 7, 5, 7, 2, 0, 2. By day, Sunday to
Saturday: 6, 7, 5, 7, 10, 12, 5. Speed limit: 60 mph 36, 50 mph 9, 40 mph 3, 30 mph 3,
20 mph 1. Light conditions for the 144 turn-and-overtake collisions of any overtaker:
daylight 130, darkness with no lighting 11, darkness with lights lit 2, darkness with lights
unlit 1. The 144 by month: 3, 11, 12, 17, 14, 14, 20, 17, 15, 11, 4, 6.

**By the turning vehicle's type, rural roads.** A further reading classed each such
collision by its first turning vehicle: car (`vehicle_type` 8 "Taxi/Private hire car" or 9),
van (19 "Van / Goods 3.5 tonnes mgw or under"), goods over 3.5 t (20, 21, or 98 "Goods vehicle
- unknown weight") and agricultural (17), on `urban_or_rural_area` 2 "Rural". Severity is
the collision's `collision_severity`.

| Turner, rural | Collisions | Killed or serious (KSI) | Fatal |
|---|---:|---:|---:|
| Car | 614 | 359 (58.5%) | 23 (3.7%) |
| Van | 96 | 54 (56.2%) | 4 |
| Goods over 3.5 t | 25 | 15 (60.0%) | 1 |
| Agricultural | 51 | 42 (82.4%) | 8 (15.7%) |

Odds ratios against a car turning, with Woolf 95% intervals, computed by the reader: KSI,
agricultural 3.31 (1.59–6.93), goods over 3.5 t 1.07 (0.47–2.41), van 0.91 (0.59–1.41);
fatal, agricultural 4.78 (2.02–11.32), goods over 3.5 t 1.07 (0.14–8.26). At 60 mph
(all areas): agricultural KSI 29 of 36, goods over 3.5 t 8 of 12, car KSI odds ratio for
agricultural 1.97 (0.83–4.68).

## Casualties

2,473 casualties in collisions involving an agricultural vehicle, 94 killed.

| Casualty type | Casualties | Killed |
|---|---:|---:|
| Car occupant | 1,320 | 41 |
| Agricultural vehicle occupant | 363 | 13 |
| Motorcyclist (all engine sizes) | 240 | 27 |
| Van occupant | 152 | 3 |
| Cyclist | 143 | 4 |
| Pedestrian | 98 | 3 |
| Bus or coach occupant | 66 | 1 |
| Other | 91 | 2 |

## Defects noticed

- **No exposure.** Nothing counts agricultural vehicles on the road, their distance driven or
  the overtakings past them. These are counts of casualties and collisions, not risks.
- **"Agricultural vehicle" is not defined** in the guide; it may cover tractors, self-propelled
  harvesters and other machines, of any size, with or without a trailer.
- **The manoeuvre codes do not say who struck whom.** A turning agricultural vehicle and an
  overtaking car are recorded side by side; which way the blame or the indicator ran is not
  recorded.
- **One code per vehicle.** A vehicle turning right after slowing carries only one manoeuvre.
- **Small numbers.** 88 fatal collisions in five years; the 144 turn-and-overtake collisions
  had 9 deaths.
- **Reporting.** Collisions on private land and farm tracks are outside the scope, and injury
  collisions not reported to the police are missing.
