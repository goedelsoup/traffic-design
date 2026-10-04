---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, pedestrians struck by e-scooters"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, struck by a vehicle flagged as an e-scooter, by where the pedestrian was, where the scooter was and severity, set beside pedestrians struck by pedal cycles, with the reader's odds ratios for severity on the footway."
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
[ridden horses](dft-stats19-2021-2025-ridden-horses.md), whose scope statement applies here too.

## What was read

Every pedestrian casualty (`casualty_class` 3) joined to the vehicle that struck them by
`vehicle_reference`; that vehicle's `escooter_flag`, `vehicle_type` and
`vehicle_location_restricted_lane`; the casualty's `pedestrian_location`,
`casualty_severity` and age; and the collision's `speed_limit`, `urban_or_rural_area`,
`police_force`, whether an officer attended, `collision_injury_based` and `collision_year`.
Counts are this catalog's own tally.

Code labels, from the data guide: `pedestrian_location` 6 "On footway or verge", 1 "Crossing
on pedestrian crossing facility", 5 "In carriageway, crossing elsewhere", 10 "Unknown or
other"; `vehicle_location_restricted_lane` 9 "Footway (pavement)", 0 "On main carriageway
(not in restricted lane)", 5 "Cycleway or shared use footway (not part of main
carriageway)"; `collision_injury_based` 0 "Based on severity reporting", 1 "Based on Injury
code reporting".

## Counts

**Pedestrians struck by an e-scooter: 1,087.** On the footway or verge 611 (56.2%); on a
crossing facility 159; crossing elsewhere in the carriageway 133; unknown or other 107; the
rest 77. Pedestrians struck by a pedal cycle: 2,727, of them 750 (27.5%) on the footway or
verge.

**On the footway or verge.**

| Striking vehicle | Pedestrians | Killed or seriously injured | Share | Killed |
|---|---:|---:|---:|---:|
| E-scooter | 611 | 137 | 22.4% | 1 |
| Pedal cycle | 750 | 232 | 30.9% | 2 |

E-scooter cases by year: 227, 233, 183, 214, 230 (2021–2025). Where the e-scooter was: footway
448, main carriageway 98, cycleway or shared-use footway 22, unknown or missing 40, cycle lane
3. Pedestrians aged under 16, 136; 16–64, 347; 65 and over, 122; age unknown, 6.

Elsewhere than the footway, e-scooters 137 of 476 KSI (28.8%), pedal cycles 651 of 1,977
(32.9%).

**The reader's odds ratios** for KSI on the footway, e-scooter against pedal cycle: crude 0.65
(0.51–0.82); Mantel–Haenszel over speed limit, area, London or not, officer attendance,
pedestrian age band and injury-based reporting, 0.68 (0.52–0.88).

## Defects noticed

- **No passing manoeuvre or distance.** Whether the pedestrian was passed, met head-on or
  stepped out is not recorded.
- **Under-reporting.** Minor collisions on the footway between a pedestrian and a cycle or
  scooter seldom reach the police, so the counts are a floor and the severity shares lean
  serious.
- **The vehicle flag predates its field**, as noted in
  [e-scooter collisions by time](dft-stats19-2021-2025-e-scooter-collisions-by-time.md).
