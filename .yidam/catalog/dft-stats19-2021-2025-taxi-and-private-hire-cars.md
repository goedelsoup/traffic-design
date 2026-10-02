---
name: "Department for Transport — road safety open data (STATS19), collision, vehicle and casualty files 2021–2025, taxis and private hire cars against cars"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025: every vehicle coded taxi or private hire car against every car, by manoeuvre, hour, urban or rural area, journey purpose, driver sex, collision severity and how the collision was reported; and taxi and car occupant casualties by casualty class and seat."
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
[pedestrians by vehicle type](dft-stats19-2021-2025-pedestrians-by-vehicle-type.md), which
gives the pedestrian casualties struck by taxis, and
[two-vehicle U-turn collisions](dft-stats19-2021-2025-u-turn-collisions.md).

**What was read:** every vehicle row's `vehicle_type`, `vehicle_manoeuvre`,
`journey_purpose_of_driver` and `sex_of_driver`; every collision row's `time`, `day_of_week`,
`urban_or_rural_area`, `collision_severity` and `did_police_officer_attend_scene_of_accident`;
every casualty row's `casualty_type`, `casualty_class`, `casualty_severity` and
`car_passenger`. Counts are by this catalog's own tally.

Code labels, from the data guide, sheet 1:
- `vehicle_type` 8 "Taxi/Private hire car", 9 "Car". `casualty_type` 8 "Taxi/Private hire car
  occupant", 9 "Car occupant". `casualty_class` 1 "Driver or rider", 2 "Passenger".
  `car_passenger` 2 "Rear seat passenger".
- `vehicle_manoeuvre` 1 "Reversing"; 2 "Parked"; 4 "Slowing or stopping"; 5 "Moving off"; 6
  "U-turn"; 9 "Turning right"; 19 "Going ahead"; 99 "unknown (self reported)".
- `journey_purpose_of_driver` 1 "Journey as part of work"; 6 "Not known or not requested".
- `did_police_officer_attend_scene_of_accident` 3 "No - accident was reported using a self
  completion  form (self rep only)" (double space in the guide).
- `urban_or_rural_area` 1 "Urban".

## Vehicles in injury collisions, 2021–2025

| | Taxi or private hire car (8) | Car (9) |
|---|---:|---:|
| Vehicles | 15,362 | 637,681 |
| Collision fatal / serious / slight | 124 / 2,780 / 12,458 | 8,242 / 126,195 / 503,244 |
| Urban | 13,528 | 410,031 |
| Collision time 22:00–04:59 | 3,201 | 63,523 |
| Driver journey as part of work | 9,047 | 43,726 |
| Journey purpose not known | 5,352 | 460,094 |
| Driver male / female / not known or missing | 12,210 / 492 / 2,660 | 334,657 / 210,140 / 92,884 |
| Reported on a self-completion form | 4,813 | 109,724 |
| Manoeuvre unknown (self reported) | 2,765 | 40,407 |
| U-turn | 388 | 4,845 |
| Moving off | 1,136 | 31,228 |
| Parked | 548 | 33,858 |

Every collision row with a taxi or a car carried a time.

**Urban collisions, manoeuvre known** (codes 99 and −1 left out):

| | Taxi or private hire car | Car |
|---|---:|---:|
| Vehicles | 10,634 | 363,442 |
| Going ahead | 4,742 | 176,073 |
| Turning right | 1,281 | 46,988 |
| Moving off | 1,062 | 23,257 |
| Waiting to go ahead | 618 | 18,995 |
| Slowing or stopping | 592 | 19,969 |
| Parked | 504 | 27,710 |
| Turning left | 501 | 17,200 |
| U-turn | 363 | 3,685 |
| Reversing | 362 | 7,387 |

## Occupant casualties, 2021–2025

| | Taxi or private hire car occupant (8) | Car occupant (9) |
|---|---:|---:|
| Casualties | 7,450 | 347,393 |
| Drivers | 3,941 | 243,753 |
| Passengers | 3,509 | 103,640 |
| Taxi passengers: rear / front seat | 2,814 / 456 | |
| Taxi passengers: killed / serious / slight | 21 / 375 / 3,113 | |
| All taxi occupants: killed / serious / slight | 39 / 695 / 6,716 | |

## Defects noticed

- **No exposure.** Great Britain's road traffic estimates report cars and taxis as one
  column, so taxi mileage is not available; these are mixes of collisions, not rates. See
  [TRA0101 and TRA0104](dft-tra0101-tra0104-vehicle-miles.md).
- **Taxi and private hire are one code.** The two cannot be told apart.
- **Off-duty use is not marked.** A taxi or private hire car driven privately keeps its code;
  journey purpose is "not known" for a third of taxis.
- **Self-reported collisions.** A taxi was more often in a collision reported on a
  self-completion form, and those carry more unknown manoeuvres. Shares of known manoeuvres
  are affected by which collisions get a police attendance.
- **Severity is the collision's.** It is the worst casualty's, not the taxi occupants'.
