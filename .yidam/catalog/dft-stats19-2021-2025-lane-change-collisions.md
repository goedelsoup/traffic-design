---
name: "Department for Transport — road safety open data (STATS19), collision and vehicle files 2021–2025, two-vehicle collisions between a vehicle changing lane and a vehicle going ahead from the same direction"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025, between exactly two vehicles: one changing lane to the left or right, the other going ahead from the same compass direction; severity, road class, speed limit, area, junction, lighting, each vehicle's type, first point of impact and drive side, against all two-vehicle collisions."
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
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision and vehicle files for the
last 5 years; the same release as
[far-side turn against opposing traffic](dft-stats19-2021-2025-far-side-turn-opposing.md).

**What was read:** every vehicle row's `vehicle_manoeuvre`, `vehicle_type`,
`vehicle_direction_from` and `first_point_of_impact`; every collision row's
`number_of_vehicles`, `collision_severity`, `first_road_class`, `speed_limit`,
`urban_or_rural_area`, `junction_detail`, `light_conditions` and `collision_year`. Counts are
by this catalog's own tally.

Code labels, from the data guide, sheet `2024_code_list`: `vehicle_manoeuvre` 11 "Changing
lane to left", 12 "Changing lane to right", 19 "Going ahead". `first_point_of_impact` 1
"Front", 2 "Back", 3 "Offside", 4 "Nearside". `first_road_class` 1 "Motorway".
`urban_or_rural_area` 2 "Rural". `light_conditions` 4 "Darkness - lights lit", 5 "Darkness -
lights unlit", 6 "Darkness - no lighting", 7 "Darkness - lighting unknown".
`vehicle_direction_from` 1 to 8 are compass points, 0 "Parked", 9 "unknown (self reported)".
Motorcycles are `vehicle_type` 2, 3, 4, 5, 23 and 97. Goods vehicles over 3.5 tonnes are 20
"Goods over 3.5t. and under 7.5t", 21 "Goods 7.5 tonnes mgw and over" and 98 "Goods vehicle -
unknown weight". 8 "Taxi/Private hire car", 9 "Car", 19 "Van / Goods 3.5 tonnes mgw or under".

**The set.** Collisions with `number_of_vehicles` 2 and exactly two vehicle rows: 317,917.
Of these, 7,890 had exactly one vehicle changing lane (11 or 12) and the other going ahead
(19). The same-direction subset requires both vehicles' `vehicle_direction_from` to be the
same compass point (1 to 8): 6,216 collisions. Of these, 3,112 had the vehicle changing lane
to the left and 3,104 to the right.

| 2021–2025, two vehicles | Lane change / going ahead, same direction | All |
|---|---:|---:|
| Collisions | 6,216 | 317,917 |
| Fatal / serious / slight | 25 / 1,002 / 5,189 | 3,057 / 61,749 / 253,111 |
| Motorway | 1,429 | 8,816 |
| 70 mph | 2,160 | 15,274 |
| 60 mph | 360 | 34,569 |
| 50 mph | 679 | 14,237 |
| 40 mph | 968 | 30,085 |
| 30 mph | 1,694 | 168,420 |
| 20 mph | 355 | 55,332 |
| Rural | 3,072 | 98,892 |
| Darkness (light conditions 4 to 7) | 1,511 | 81,374 |
| Including a motorcycle | 1,274 | 64,704 |
| Including a motorcycle: fatal / serious / slight | 10 / 415 / 849 | 911 / 18,125 / 45,668 |
| Motorway: fatal / serious / slight | 7 / 204 / 1,218 | 142 / 1,357 / 7,317 |

`junction_detail` 0 "Not at junction or within 20 metres" held 4,877 of the 6,216. By year,
2021 to 2025, the set held 1,282, 1,324, 1,269, 1,144 and 1,197 collisions.

By vehicle type, within the 6,216:

| | Vehicle changing lane | Vehicle going ahead |
|---|---:|---:|
| Car or taxi / private hire car | 3,950 | 4,157 |
| Goods over 3.5 t or unknown weight | 1,069 | 316 |
| Van / goods 3.5 t or under | 489 | 280 |
| Motorcycle | 316 | 981 |
| Pedal cycle | 232 | 282 |
| Minibus, bus or coach | 47 | 156 |
| Any other | 113 | 44 |

On motorways the vehicle changing lane was a goods vehicle over 3.5 tonnes or of unknown
weight in 557 of the 1,429. Across all 635,834 vehicle rows in two-vehicle collisions, 14,047
were of those types.

By severity and the type of the vehicle going ahead: motorcycle 4 fatal, 303 serious, 674
slight; car or taxi 14, 502, 3,641; pedal cycle 2, 71, 209.

First point of impact, within the 6,216:

| | Changing lane to left (3,112) | Changing lane to right (3,104) |
|---|---:|---:|
| Lane changer: front / back / offside / nearside | 811 / 323 / 213 / 1,583 | 653 / 484 / 1,571 / 222 |
| Going-ahead vehicle: front / back / offside / nearside | 700 / 403 / 1,674 / 202 | 963 / 300 / 252 / 1,485 |

The remainder in each row is "Did not impact", unknown or missing.

**Impact points paired.** A later reading paired the two vehicles' `first_point_of_impact`
within each collision of the same-direction set. `first_point_of_impact` 0 "Did not impact",
9 "unknown (self reported)", -1 "Data missing or out of range". Vehicle going ahead struck
first on its front:

| Changer's first point of impact | Changing left (of 700) | Changing right (of 963) |
|---|---:|---:|
| Back | 287 | 434 |
| Nearside | 212 | 58 |
| Offside | 50 | 287 |
| Front | 117 | 123 |
| Did not impact, unknown or missing | 34 | 61 |

The reverse, changer struck first on its front and the vehicle going ahead on its back: 344
changing left, 255 changing right. Side to side on the side moved towards (going-ahead
offside with changer nearside when moving left; going-ahead nearside with changer offside
when moving right): 1,293 and 1,198.

**Drive side.** A later reading added the vehicle file's `vehicle_left_hand_drive`: 1 "No",
2 "Yes", 9 "Unknown", -1 "Data missing or out of range" (sheet `2024_code_list`). Lane
changers in the same-direction set, by type and drive side:

| Lane changer | Changing left | Changing right |
|---|---:|---:|
| Goods over 3.5 t or unknown weight, right-hand drive (1) | 562 | 286 |
| Goods over 3.5 t or unknown weight, left-hand drive (2) | 17 | 151 |
| Goods over 3.5 t or unknown weight, drive side unknown (9) | 29 | 23 |
| Car, right-hand drive (1) | 1,842 | 1,829 |
| Car, left-hand drive (2) | 20 | 29 |

One further heavy goods changer had the field missing. Across the 635,834 vehicle rows in
two-vehicle collisions, the heavy goods types were 11,908 right-hand drive, 771 left-hand
drive, 1,364 unknown and 4 missing. Cars were 359,968, 4,913, 48,417 and 72.

Most common paired impact points: right-hand-drive heavy goods changing left, going-ahead
vehicle offside with changer nearside, 310 of 562; left-hand-drive heavy goods changing
right, going-ahead nearside with changer offside, 77 of 151. The vehicle going ahead was a car
(type 9) in 531 of 562 and 141 of 151.

**Rear-ends by junction control.** A later reading took, from the same two-vehicle file,
collisions with exactly two vehicle rows where one was struck first on its `Back` (2), the
lead, and the other first on its `Front` (1), the follower, both from the same
`vehicle_direction_from` (unknown and missing excluded), with the follower's
`vehicle_manoeuvre` 19 "Going ahead", 4 "Slowing or stopping" or 5 "Moving off": 47,761.
It added the collision fields `junction_control` (2 "Auto traffic signal", 4 "Give way or
uncontrolled") and `junction_location` (1 "Approaching junction or waiting/parked at
junction approach"). Junctions are `junction_detail` 13, 16, 17 or 19; "Not at junction"
is 0. Speed limit 20 or 30 against 40–70. Lead vehicle's manoeuvre:

| Control, limit | Set | Waiting to go ahead (3) | Slowing or stopping (4) | Going ahead (19) | Moving off (5) | Other |
|---|---:|---:|---:|---:|---:|---:|
| Signals, 20–30 | 3,550 | 1,445 | 697 | 678 | 224 | 506 |
| Signals, 40–70 | 944 | 353 | 267 | 166 | 50 | 108 |
| Give way or uncontrolled, 20–30 | 7,710 | 1,627 | 1,665 | 1,686 | 203 | 2,529 |
| Give way or uncontrolled, 40–70 | 3,144 | 482 | 711 | 464 | 66 | 1,421 |
| Not at junction, 20–30 | 12,761 | 3,839 | 3,164 | 3,948 | 481 | 1,329 |
| Not at junction, 40–70 | 16,894 | 3,282 | 5,080 | 6,563 | 473 | 1,496 |

On the approach (`junction_location` 1) only: signals 20–30, 2,706, of which waiting 1,253
and slowing 555; signals 40–70, 724, waiting 300 and slowing 219; give way 20–30, 4,860,
waiting 1,104 and slowing 1,090; give way 40–70, 1,946, waiting 342 and slowing 499. No
signal rear-end had the lead's manoeuvre unknown or missing. Fatal or serious at signals:
104 of 964 with the lead slowing or stopping, 127 of 1,798 with it waiting.

Computed here (Woolf intervals; Mantel–Haenszel across the two limit bands): odds of a lead
slowing rather than waiting, signals against give way, 0.48 (0.44–0.53); on the approach
0.46 (0.41–0.52). Odds of slowing rather than waiting at 40–70 against 20–30: signals 1.57
(1.31–1.88), give way 1.44 (1.26–1.65); approach only 1.65 (1.35–2.01) and 1.48
(1.26–1.74). Ratio of the two speed effects, signals over give way, 1.09 (0.87–1.36);
approach only 1.12 (0.86–1.44). Fatal or serious, slowing against waiting at signals,
1.59 (1.21–2.09).

## Defects noticed

- **No exposure.** No count of lane changes made or of traffic on each road class, so these
  compare crash mixes, not risks.
- **Which vehicle changed lane is the police's coding.** Who moved, and who was at fault, is
  not recorded by the manoeuvre code alone; contributory factors were not read.
- **Directions are compass points.** On a curving road two vehicles in the same stream may be
  given different points and fall outside the set; some opposing or crossing pairs may fall
  in.
- **No signal phase.** STATS19 does not record whether the signal was green, amber or red,
  so a lead "slowing or stopping" at signals may be stopping for amber, for red, or for a
  queue ahead. "Waiting to go ahead" mixes a queue at red with traffic held up downstream.
- **Two-vehicle set only.** A lane change that makes a third vehicle brake and be struck from
  behind is left out, as are lane changes coded with some other manoeuvre for the second
  vehicle (for example slowing or stopping).
- **Collision severity is the worst casualty's.** It does not say which road user was hurt.
  Casualty rows were not read.
- **Severity coding changed across forces.** Forces using injury-based reporting record more
  injuries as serious. The adjusted severity fields were not used.
- **Driving side.** Great Britain keeps left, so the nearside is the left.
- **Drive side is the vehicle's, not the driver's view.** The field records where the steering
  wheel is. It says nothing of mirrors, cameras or what the driver could see.
