---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, motorway slip roads and vehicles leaving the main road"
description: "Police-recorded injury collisions in Great Britain, 2021–2025, on motorway and A(M) roads: the manoeuvres of vehicles coded as leaving the main road against mainline vehicles away from junctions, and the share and severity of slip-road collisions in which a queued vehicle approaching the junction was struck from behind."
type: dataset
obtained: true
retrieved: 2026-10-04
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

Department for Transport, *Road safety open data*, the collision and vehicle files for the
last 5 years; the same release as
[mobility scooter riders](dft-stats19-2021-2025-mobility-scooter-riders.md), whose scope
statement ("personal injury collisions on public roads that are reported to the police")
applies here too.

## What was read

The collision's `first_road_class`, `road_type`, `collision_severity`,
`collision_injury_based` and `collision_year`, and every vehicle row's `junction_location`,
`vehicle_manoeuvre` (falling back to `vehicle_manoeuvre_historic` where it is −1) and
`first_point_of_impact`. Counts are this catalog's own tally.

Code labels, from the data guide: `first_road_class` 1 "Motorway", 2 "A(M)"; `road_type` 7
"Slip road"; `junction_location` 0 "Not at or within 20 metres of junction", 1 "Approaching
junction or waiting/parked at junction approach", 5 "Leaving main road";
`vehicle_manoeuvre` 3 "Waiting to go ahead", 4 "Slowing or stopping", 11 "Changing lane to
left", 99 "unknown (self reported)"; `first_point_of_impact` 2 "Back";
`collision_severity` 1 "Fatal", 2 "Serious", 3 "Slight"; `collision_injury_based` 0 "Based
on severity reporting", 1 "Based on Injury code reporting".

## Counts

Motorway and A(M) collisions: 16,691. Of these, coded `road_type` 7: 444, 455, 448, 400 and
419 in 2021 to 2025, 2,166 in all; none was coded 12 "One way street/Slip road".

**Vehicles leaving the main road against mainline vehicles.** Vehicles on motorway-class
roads with a known manoeuvre (not −1 or 99):

| | Leaving main road (5) | Not at a junction (0) |
|---|---:|---:|
| Vehicles | 130 | 31,921 |
| Changing lane to left (11) | 17 (13.1%) | 1,363 (4.3%) |
| Waiting or slowing (3, 4) | 33 (25.4%) | 5,984 (18.7%) |

Crude odds ratio for changing lane to the left, leaving against mainline: 3.37 (2.02–5.63).

**Queued vehicles struck from behind on slip roads.** A collision is counted where any
vehicle was approaching the junction (1), waiting or slowing (3, 4) and first struck in the
back (2):

| | Queue rear-end | Other slip-road collisions |
|---|---:|---:|
| Collisions | 139 (6.4%) | 2,027 |
| Fatal / serious / slight, severity reporting | 0 / 6 / 54 | 11 / 40 / 242 |
| Fatal / serious / slight, injury-code reporting | 0 / 7 / 72 | 21 / 301 / 1,412 |
| Killed or seriously injured | 13 (9.4%) | 373 (18.4%) |

Mantel–Haenszel odds ratio for a fatal or serious collision, queue rear-end against other
slip-road collisions, over `collision_injury_based`: 0.46 (0.26–0.84).

## Defects noticed

- **Entry and exit slip roads are not told apart.** `road_type` 7 covers both. A queued
  vehicle approaching a junction on a slip road is most likely on an exit slip at its
  terminal junction, but the files do not say so.
- **"Leaving main road" is rarely coded on motorways.** 130 vehicles in five years is far
  fewer than the exits implied by 2,166 slip-road collisions, so most exiting vehicles are
  coded otherwise, and the 130 may not be typical.
- **No queue length or spill-back.** Whether a queue reached the main carriageway is not
  recorded, nor where on the slip road the collision was.
- **No exposure.** These are shares of injury collisions, not rates per exiting vehicle.
- **Collisions without injury are missing**, so conflicts that end without injury are not
  counted.
