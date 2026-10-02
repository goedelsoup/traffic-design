---
name: "Department for Transport — road safety open data (STATS19), collision, vehicle and casualty files 2021–2025, collisions with an animal in the carriageway"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025, where any animal other than a ridden horse was recorded in the carriageway: year, severity, area, speed limit, road type, light, vehicles, month and day, whether a vehicle struck the animal and whether it left the carriageway, and casualties by road user type, against all collisions."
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
for the last 5 years. This is the same release as
[oil or diesel](dft-stats19-2021-2025-oil-or-diesel.md), and this entry follows its method.

## What was read

Every collision row's `carriageway_hazards`, `carriageway_hazards_historic`,
`collision_year`, `date`, `day_of_week`, `collision_severity`, `number_of_vehicles`,
`urban_or_rural_area`, `speed_limit`, `road_type`, `light_conditions` and
`road_surface_conditions`. Every vehicle row's `vehicle_type`, `hit_object_in_carriageway`
and `vehicle_leaving_carriageway`. Every casualty row's `casualty_type` and
`casualty_severity`. Vehicle and casualty rows were joined to their collision by
`collision_index`. Counts are this catalog's own tally.

Code labels, from the data guide:
- `carriageway_hazards` 20 "Any animal in carriageway (except ridden horse)". The field is
  "New field added with the 2024 data - data collected in or converted to the 2024 STATS19
  specification".
- `carriageway_hazards_historic` 4 "Dog on road", 5 "Other animal on road", 7 "Any animal in
  carriageway (except ridden horse)", "data collected in the 2011 STATS19 specification (or
  earlier)".
- `hit_object_in_carriageway` 12 "Any animal (except ridden horse)".
- `vehicle_leaving_carriageway` 0 "Did not leave carriageway", 9 "unknown (self reported)",
  -1 "Data missing or out of range". Every other code is a way of leaving.
- `light_conditions` 1 "Daylight", 4 "Darkness - lights lit", 5 "Darkness - lights unlit",
  6 "Darkness - no lighting", 7 "Darkness - lighting unknown".
- `road_type` 6 "Single carriageway", 3 "Dual carriageway". `urban_or_rural_area` 1 "Urban",
  2 "Rural". `day_of_week` 1 "Sunday", 7 "Saturday". Severity 1 "Fatal", 2 "Serious",
  3 "Slight".
- `vehicle_type` 9 "Car"; 3, 4 and 5 are motorcycles up to 125cc, over 125cc up to 500cc,
  and over 500cc; 1 "Pedal cycle"; 19 "Van / Goods 3.5 tonnes mgw or under".
- `casualty_type` groups as in the oil-or-diesel entry: motorcyclist 2, 3, 4, 5, 23 and 97;
  car or taxi occupant 8 and 9.

## Collisions with an animal in the carriageway (carriageway_hazards 20)

| Year | All collisions | Hazard 20 | of which historic code 7 |
|---|---:|---:|---:|
| 2021 | 101,087 | 342 | 342 |
| 2022 | 106,004 | 333 | 333 |
| 2023 | 104,258 | 275 | 275 |
| 2024 | 100,927 | 265 | 100 |
| 2025 | 101,525 | 271 | 66 |

The remaining 2024 and 2025 rows carry historic code −1. No hazard-20 collision carries
historic codes 4 or 5.

| | Hazard 20 | All collisions |
|---|---:|---:|
| Collisions | 1,486 | 513,801 |
| Fatal / serious / slight | 11 / 404 / 1,071 | 7,553 / 116,813 / 389,435 |
| Rural / urban | 1,173 / 312 | 168,429 / 345,314 |
| Speed limit 20 / 30 / 40 / 50 / 60 / 70 mph | 77 / 292 / 161 / 120 / 730 / 106 | 88,096 / 267,325 / 44,750 / 22,666 / 62,703 / 28,258 |
| Rural and 60 mph | 720 | — |
| Single carriageway / dual | 1,260 / 172 | 373,065 / 76,119 |
| Daylight | 689 | 368,193 |
| Darkness, lights lit / unlit / no lighting / unknown | 198 / 13 / 561 / 25 | 105,834 / 3,706 / 27,438 / 8,596 |
| One vehicle / two / three or more | 1,070 / 319 / 97 | 150,641 / 317,917 / 45,243 |
| Surface dry / wet or damp | 961 / 471 | 374,268 / 120,572 |
| Sunday / Saturday | 238 / 234 | 57,781 / 70,578 |

By month, January to December, hazard 20: 102, 97, 101, 110, 132, 140, 136, 156, 119, 149,
141, 103. All collisions: 39,815, 35,179, 40,094, 40,107, 45,204, 46,511, 45,204, 42,591,
45,083, 45,870, 46,835, 41,308.

## Whether a vehicle struck the animal

- 1,201 vehicles in all collisions are coded `hit_object_in_carriageway` 12. They belong to
  1,140 collisions: 498 coded hazard 20 and 642 not. Of the 642, 559 have hazard 0 "None".
  Either code marks 2,128 collisions in all.
- Of the 1,070 single-vehicle hazard-20 collisions:

  | | Vehicle struck the animal | No vehicle struck it |
  |---|---:|---:|
  | Collisions | 415 | 655 |
  | Fatal / serious / slight | 5 / 154 / 256 | 1 / 160 / 494 |
  | Vehicle left the carriageway | 113 | 453 |
  | Car | 190 | 533 |
  | Motorcycle (types 3, 4, 5) | 168 | 49 |
  | Pedal cycle | 26 | 18 |
  | Van (type 19) | 12 | 29 |

## Casualties

| Casualty | Hazard 20 | fatal | serious | single-vehicle | All collisions | fatal | serious | single-vehicle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cyclist | 65 | 1 | 35 | 42 | 77,741 | 450 | 19,053 | 3,271 |
| Motorcyclist | 282 | 6 | 150 | 235 | 81,166 | 1,701 | 26,011 | 12,608 |
| Car or taxi occupant | 1,405 | 2 | 220 | 879 | 354,843 | 3,510 | 48,848 | 56,165 |
| Pedestrian | 58 | 1 | 23 | 52 | 94,398 | 1,924 | 27,168 | 88,140 |
| Other | 112 | 1 | 20 | 63 | 44,673 | 448 | 7,931 | 10,500 |

1,922 casualties in hazard-20 collisions, of 652,821 in all.

## Defects noticed

- **The hazard field misses most animal strikes.** 642 collisions have a vehicle that hit an
  animal but no hazard 20, against 498 with both. The hazard field alone undercounts.
- **The 2024 change.** Hazard 20 rows for 2021–2023 all carry the historic code 7. From 2024
  most carry −1. The yearly count fell from 342 in 2021 to 265–275 from 2023, so the drop
  began before the field changed.
- **Which animal is not recorded.** Code 20 lumps deer, livestock, dogs and the rest, and
  the historic dog code is not used in these years.
- **"No vehicle struck it" is not "swerved".** The files record no avoidance manoeuvre. A
  vehicle that left the road without hitting the animal may have swerved, braked or been
  struck by another vehicle.
- **Injury collisions only.** Strikes with damage only, or that no police attended, are
  missing.
- **No exposure.** Nothing counts animals, traffic or distance travelled by road type or hour.
  These are shares, not risks.
