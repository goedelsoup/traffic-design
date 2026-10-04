---
name: "Department for Transport — road safety open data (STATS19), collision, vehicle and casualty files 2021–2025, collisions with a vehicle in a bus lane or busway"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025, in which at least one vehicle was coded as in a bus lane or busway: severity, area, junction, the types and manoeuvres of the vehicles in the lane, the casualties by type, the pedestrians by location and striking vehicle, and the other vehicle's manoeuvre in two-vehicle collisions."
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
    description: open dataset data guide 2025 (code lists and conversion sheet), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
for the last 5 years; the same release as
[bus and coach passengers](dft-stats19-2021-2025-bus-and-coach-passengers.md) and
[pedestrians by vehicle type](dft-stats19-2021-2025-pedestrians-by-vehicle-type.md).

**What was read:** every vehicle row's `vehicle_location_restricted_lane`, `vehicle_type`,
`vehicle_manoeuvre` and `vehicle_reference`; every collision row's `collision_severity`,
`urban_or_rural_area`, `junction_detail` and `collision_year`; every casualty row's
`casualty_type`, `casualty_class`, `casualty_severity`, `pedestrian_location` and
`vehicle_reference`. Counts are by this catalog's own tally.

## Codes, from the data guide

- `vehicle_location_restricted_lane` (2024 specification) 0 "On main carriageway (not in
  restricted lane)", 2 "Bus lane or Busway". The conversion sheet maps the historic codes 2
  "Bus lane" and 3 "Busway (including guided busway)" both to 2 "Bus lane or Busway".
- `vehicle_manoeuvre` 4 "Slowing or stopping", 5 "Moving off", 7 "Turning left", 9 "Turning
  right", 11 "Changing lane to left", 19 "Going ahead".
- `pedestrian_location` 1 "Crossing on pedestrian crossing facility", 5 "In carriageway,
  crossing elsewhere", 6 "On footway or verge".
- Vehicle groups used here: bus or minibus is `vehicle_type` 10 and 11; motorcycle 2, 3, 4,
  5, 23 and 97; pedal cycle 1; taxi or private hire car 8; car 9; van 19.

## Counts

**The set.** Of 513,801 collisions, 3,838 had at least one vehicle coded 2 "Bus lane or
Busway": 26 fatal, 904 serious and 2,908 slight. Urban 3,719, rural 119. One vehicle 1,534,
two vehicles 2,135, three or more 169. By year, 2021 to 2025: 706, 790, 806, 768, 768.
`junction_detail`: not at a junction 1,410; T or staggered junction 1,414; crossroads 264;
more than four arms 125; private drive or entrance 143; other junction 445.

**Vehicles coded in the lane: 4,491.** Bus or minibus 1,957; car 909; motorcycle 728; pedal
cycle 567; taxi or private hire car 154; van 99; other 77. Their manoeuvres: going ahead
2,112; moving off 564; slowing or stopping 441.

**Casualties: 4,575**, of whom 26 killed and 951 serious. By `casualty_type`: bus or coach
occupant 1,494; pedestrian 777; pedal cyclist 699; car occupant 676; motorcyclist (types 2,
3, 4, 5, 23, 97) 757.

**Pedestrians: 777**, in 752 collisions; 21 killed, 246 serious, 510 slight.

| Striking vehicle | Pedestrians | Killed | Serious |
|---|---:|---:|---:|
| Bus or minibus | 464 | 16 | 159 |
| Car | 132 | 2 | 40 |
| Motorcycle | 87 | 2 | 23 |
| Taxi or private hire car | 46 | 0 | 12 |
| Pedal cycle | 22 | 0 | 4 |
| Van | 16 | 1 | 6 |

The striking vehicle was itself coded in the bus lane for 741 of the 777. By location: in
carriageway, crossing elsewhere 238; on footway or verge 170; on a crossing facility 108;
within 50 m of a crossing 90; in carriageway, not crossing 68; unknown or other 62.

Of the 170 on footway or verge, 141 were struck by a bus or minibus; 3 were killed and 42
seriously hurt. The bus was slowing or stopping in 48, moving off in 38 and going ahead in
34.

**Footway pedestrians struck by a bus, in the lane and out of it.** A later reading added
`first_point_of_impact`, `bus_or_coach_passenger`, `age_of_casualty` and `light_conditions`.
Of the 141, the striking bus was itself coded 2 in 140 and 99 "unknown (self reported)" in
one. For those 140, against the 535 footway-or-verge pedestrians struck by a bus or minibus
coded 0, on the main carriageway:

| | In the bus lane (140) | On the main carriageway (535) |
|---|---:|---:|
| Slowing or stopping | 48 | 110 |
| Moving off | 38 | 90 |
| Going ahead | 33 | 270 |
| First impact nearside | 58 | 276 |
| First impact front | 40 | 145 |
| Did not impact | 28 | 59 |
| Not at or within 20 m of a junction (`junction_detail` 0) | 76 | 327 |
| Collision had a casualty boarding or alighting (`bus_or_coach_passenger` 1 or 2) | 0 | 3 |
| Killed / serious (`casualty_severity`) | 3 / 36 | 6 / 132 |

The reader's odds ratios, bus lane against main carriageway (Woolf intervals): slowing,
stopping or moving off 2.67 (1.82–3.91); going ahead 0.30 (0.20–0.46); first impact
nearside 0.66 (0.46–0.97); did not impact 2.02 (1.23–3.31).

**Two-vehicle collisions with exactly one vehicle in the lane: 1,548** (3 fatal, 351
serious). The other vehicle was turning left in 417, going ahead in 415, turning right in
330 and changing lane to the left in 79.

| Vehicle in the lane | Collisions | Fatal | Serious | Other turning left | Other turning right | Other going ahead |
|---|---:|---:|---:|---:|---:|---:|
| Motorcycle | 439 | 2 | 123 | 188 | 155 | 19 |
| Pedal cycle | 292 | 0 | 74 | 78 | 78 | 67 |
| Bus or minibus | 410 | 1 | 83 | 106 | 24 | 147 |

## Defects noticed

- **Severity of the 141 misattributed.** The earlier sentence "141 were struck by a bus or
  minibus; 3 were killed and 42 seriously hurt" gives the severity of all 170 footway or
  verge pedestrians. The 141 struck by a bus or minibus were 3 killed and 36 serious by
  `casualty_severity` (found on recount in a later reading).
- **No stop location.** Nothing records whether a collision was at or near a bus stop, and
  no casualty boarding or alighting appears in any of the footway collisions above.

- **No exposure.** No count of bus-lane length, of vehicles using bus lanes, or of the
  traffic beside them. These compare crash mixes, not risks.
- **Bus lane and busway are one code.** The 2024 specification merges them, so a kerbside
  bus lane and a segregated busway cannot be told apart.
- **Vehicle location only.** The field records where a vehicle was, not whether the lane was
  in operation at that hour, nor which side of the road it lay on. Contraflow lanes are not
  marked.
- **One vehicle per casualty.** A pedestrian's `vehicle_reference` names one vehicle; that
  it is the striking vehicle is the usual reading of STATS19, not a quoted sentence.
- **Severity recording changed.** Forces using injury-based reporting record more injuries
  as serious. The adjusted severity fields were not used.
- **Converted codes.** Years before 2024 were converted to the 2024 specification by the
  Department; the conversion was not checked against the historic field here.
