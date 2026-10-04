---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, roundabout central island and kerb strikes"
description: "Police-recorded injury collisions on roundabouts in Great Britain, 2021–2025: vehicles coded as hitting the central island of the roundabout or a kerb, by collision severity, where the vehicle was in the junction, light, area, vehicle type and the severity of single-vehicle collisions."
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

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
for the last 5 years; the same release as
[mobility scooter riders](dft-stats19-2021-2025-mobility-scooter-riders.md), whose scope
statement ("personal injury collisions on public roads that are reported to the police")
applies here too.

## What was read

Collisions with `road_type` 1 "Roundabout"; their vehicles' `hit_object_in_carriageway`,
`hit_object_off_carriageway`, `junction_location`, `vehicle_type`; the collision's
`collision_severity`, `number_of_vehicles`, `light_conditions`, `urban_or_rural_area` and
`speed_limit`; and casualty rows for riders. Counts are this catalog's own tally.

Code labels, from the data guide: `hit_object_in_carriageway` 9 "Central island of
roundabout", 10 "Kerb", 7 "Bollard or refuge"; `junction_location` 3 "Leaving roundabout", 4
"Entering roundabout", 8 "Mid Junction - on roundabout or on main road". "Dark" is
`light_conditions` 4–7. "Any fixed object" is a vehicle coded 5, 6, 7, 9, 10 or 11 in the
carriageway, or any off-carriageway object other than none, unknown, "Submerged in water" or
"Entered ditch".

## Counts, roundabouts, 2021–2025

31,178 collisions and 58,703 vehicles. Vehicles hitting the central island 818, a kerb 966.

| Collision severity | Collisions | Central island | Kerb | Any fixed object | Single vehicle |
|---|---:|---:|---:|---:|---:|
| Fatal | 158 | 25 (15.8%) | 12 (7.6%) | 66 (41.8%) | 90 (57.0%) |
| Serious | 5,207 | 227 (4.4%) | 231 (4.4%) | 879 (16.9%) | 1,419 (27.3%) |
| Slight | 25,813 | 535 (2.1%) | 702 (2.7%) | 2,495 (9.7%) | 3,658 (14.2%) |

**Where the vehicle was.** Island strikes: entering 453, on the roundabout 175, leaving 91,
approaching 49, not at the junction 40. Kerb strikes: leaving 315, entering 277, on the
roundabout 208, not at the junction 88, approaching 54.

**Light and area.** In darkness: island 443 of 818 vehicles (54.2%), kerb 421 of 966
(43.6%), all roundabout vehicles 16,152 of 58,703 (27.5%). Rural: island 55.0%, kerb 43.5%.
Speed limit of island strikes: 20 mph 33, 30 mph 314, 40 mph 162, 50 mph 76, 60 mph 148,
70 mph 85.

**Vehicles.** Island: car or taxi 661 (80.8%), motorcycle 76 (9.3%), pedal cycle 28. Kerb:
692 (71.6%), 171 (17.7%), 35. All roundabout vehicles: motorcycle 9.5%.

**Single-vehicle collisions, killed or seriously injured (KSI).** Island 206 of 549 (37.5%),
kerb 164 of 536 (30.6%), all other single-vehicle roundabout collisions 1,139 of 4,082
(27.9%). The reader's odds ratios against the other single-vehicle collisions: island 1.55
(1.29–1.87), kerb 1.14 (0.94–1.39).

**Motorcycle riders hurt.** Their own machine hit the island: 76, 42 KSI (55.3%), 7 killed.
A kerb: 168, 88 (52.4%), 5 killed. Neither: 5,061, 1,305 (25.8%), 31 killed.

**Years.** Collisions with an island strike: 149, 161, 143, 158 and 176 in 2021–2025.

## Defects noticed

- **Injury collisions only.** Damage-only island strikes are not here.
- **Several objects per vehicle are not coded.** Each vehicle has one object in the
  carriageway and one off it, so a vehicle that rode over the kerb into the island may be
  coded either way.
- **"Kerb" is any kerb.** The splitter-island and approach kerbs are not distinguished.
- **The other single-vehicle collisions include pedestrians struck,** so the odds-ratio
  baseline mixes collision types.
- **Not comparable with the US review.** NCHRP 1043's 76% "curb" is of 46 fatal crashes,
  2005–2013, coded differently, not of British collisions.
