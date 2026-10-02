---
name: "Department for Transport — road safety open data (STATS19), collision, vehicle and casualty files 2021–2025, bus–pedal cycle collisions with both in a bus lane"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025, between exactly two vehicles, one a bus, coach or minibus and the other a pedal cycle, split by whether both, one or neither was coded in a bus lane or busway; manoeuvres, points of impact, junction, speed limit and severity."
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
[bus-lane collisions](dft-stats19-2021-2025-bus-lane-collisions.md), which counts every
vehicle in a bus lane.

**What was read:** every vehicle row's `vehicle_type`, `vehicle_location_restricted_lane`,
`vehicle_manoeuvre` and `first_point_of_impact`; every collision row's `collision_severity`,
`urban_or_rural_area`, `junction_detail`, `speed_limit` and `collision_year`; every casualty
row's `casualty_type` and `casualty_severity`. Counts are by this catalog's own tally.

## Codes, from the data guide

- `vehicle_type` 1 pedal cycle; 10 minibus; 11 "Bus or coach (17 or more pass seats)".
- `vehicle_location_restricted_lane` 0 "On main carriageway (not in restricted lane)", 2 "Bus
  lane or Busway".
- `vehicle_manoeuvre` 2 "Parked", 3 "Waiting to go ahead", 4 "Slowing or stopping", 5
  "Moving off", 7–10 turning or waiting to turn left or right, 11 "Changing lane to left", 12
  "Changing lane to right", 13 "Over taking moving vehicle on its offside", 14 "Overtaking
  stationary vehicle on its offside", 15 "Overtaking on nearside (passengers side nearest
  kerb)", 19 "Going ahead".
- `first_point_of_impact` 1 "Front", 2 "Back", 3 "Offside", 4 "Nearside".
- `junction_detail` 0 "Not at junction or within 20 metres".

## Counts

The set is collisions with exactly two vehicles, one of type 10 or 11 and one of type 1.

| Group | Collisions | Fatal | Serious | Urban |
|---|---:|---:|---:|---:|
| Both in bus lane | 64 | 1 | 17 | 57 |
| Bus in lane, cycle on main carriageway | 46 | 0 | 15 | 43 |
| Cycle in lane, bus on main carriageway | 14 | 0 | 4 | 13 |
| Neither in a restricted lane | 897 | 12 | 236 | 785 |

**Both in the lane (64).** Bus or coach 62, minibus 2. By year, 2021 to 2025: 15, 12, 12,
16, 9. Not at a junction 34. Speed limit 20 mph 31, 30 mph 26, 40 mph 7. Cyclist casualties
61: 1 killed, 16 serious, 44 slight; 6 bus occupants also hurt.

| Manoeuvre or impact | Both in lane (64) | Neither in a restricted lane (897) |
|---|---:|---:|
| Bus parked, waiting to go ahead, slowing or stopping, or moving off | 25 | 185 |
| Bus turning or waiting to turn | 4 | 151 |
| Bus overtaking (codes 13–15) | 8 | 107 |
| Bus going ahead | 26 | 429 |
| Cycle going ahead | 40 | 587 |
| Cycle changing lane (all to the right in the lane group) | 5 | 29 |
| Cycle turning or waiting to turn | 7 | 117 |
| Cycle's front struck bus's back | 9 | 51 |
| — of those, bus parked, waiting, slowing, stopping or moving off | 7 | 35 |
| Bus's front struck cycle's back | 5 | 77 |
| Not at a junction | 34 | 342 |
| 20 mph limit | 31 | 341 |
| Fatal or serious | 18 | 248 |

In the lane group the bus manoeuvres were going ahead 26, moving off 8, waiting to go ahead 7,
slowing or stopping 5, parked 5, overtaking a moving vehicle on its offside 5, overtaking on
the nearside 3, turning right 2. In 2 of the 3 nearside overtakes the cycle was changing lane
to the right.

## Defects noticed

- **Few cases.** 64 collisions in five years; the differences from the comparison group rest
  on counts of 4 to 25.
- **The comparison group is not the same streets.** "Neither in a restricted lane" includes
  roads with no bus lane, so lane and street differ at once.
- **No exposure.** No count of buses or cyclists using the lanes, so no risk per trip.
- **No stop locations.** Whether a slowing, stopping or parked bus was at a bus stop is not
  recorded.
- **Bus lane and busway share one code**, and the field does not say whether the lane was in
  operation; see the bus-lane catalog's defects.
- **Severity recording changed** across forces; the adjusted severity fields were not used.
