---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, mobility scooter riders hurt and pedestrians hurt by mobility scooters"
description: "Police-recorded mobility scooter rider casualties in Great Britain, 2021–2025, by year, severity, age, where the scooter was, its manoeuvre, overturning and the other vehicle; and pedestrians hurt in collisions with a mobility scooter, by where they were."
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

Every casualty row's `casualty_type`, `casualty_class`, `casualty_severity`,
`age_of_casualty`, `sex_of_casualty` and `pedestrian_location`; the casualty's own vehicle,
joined by `collision_index` and `vehicle_reference`, for `vehicle_type`,
`vehicle_location_restricted_lane`, `vehicle_manoeuvre`, `skidding_and_overturning` and
`hit_object_in_carriageway`; the other vehicles in the same collision; and the collision's
`number_of_vehicles`, `junction_detail`, `pedestrian_crossing`, `speed_limit`,
`urban_or_rural_area` and `light_conditions`. Counts are this catalog's own tally. Every rider
row joined to a vehicle of type 22.

Code labels, from the data guide, sheet `2024_code_list`:
- `casualty_type` 22 "Mobility scooter rider", "introduced in 2011 specification";
  `vehicle_type` 22 "Mobility scooter".
- `vehicle_location_restricted_lane` 0 "On main carriageway (not in restricted lane)"; 9
  "Footway (pavement)".
- `skidding_and_overturning` 5 "Overturned"; 2 "Skidded and overturned".
- `hit_object_in_carriageway` 10 "Kerb".
- `pedestrian_crossing` 0 "No physical crossing facility within 50m".
- `junction_detail` 0 "Not at junction or within 20 metres".
- `pedestrian_location` 6 "On footway or verge".

## Mobility scooter riders hurt

| | Riders | All pedestrians, for comparison |
|---|---:|---:|
| Casualties | 1,339 | 94,398 |
| Fatal | 55 | 1,924 |
| Female | 531 | 42,547 |
| Aged 75 or over (age_of_casualty) | 439 | 6,966 |
| Fatal, aged 75 or over | 35 | 490 |

Of the 1,339 riders: by year, 256 in 2021, 279 in 2022, 263 in 2023, 270 in 2024 and 271 in
2025. 1,307 were of known age, with a median of 66; 695 were 65 or over. 975 were slightly
and 309 seriously injured.

**The scooter.** On the main carriageway 1,062; on the footway 205; in a cycle lane 12; on a
cycleway or shared footway 12; unknown or missing 43. Going ahead 978, moving off 147, turning
right 36, turning left 33. Overturned 222, and skidded and overturned 21. Hit a kerb 19.

**The collision.** One vehicle 124, two vehicles 1,186, three 29. In the two-vehicle
collisions the other vehicle was a car in 902 and a van of 3.5 t or under in 123; it was going
ahead in 597, turning right in 133, turning left in 99, moving off in 84 and reversing in 82.
Not at a junction 619; at a T or staggered junction 423. No crossing facility within 50 m 888;
a light crossing 127, a Zebra 95, a pedestrian phase at a signal 91, a central refuge 80.
Speed limit 30 mph 1,033, 20 mph 203. Urban 1,160. Daylight 1,153.

Of the 55 killed, 42 were in two-vehicle collisions and 9 in one-vehicle collisions.

## Severity by where the scooter was

A later reading took riders (`casualty_class` 1) of a `vehicle_type` 22 vehicle and split them
by that vehicle's `vehicle_location_restricted_lane`, 9 "Footway (pavement)" against 0 "On
main carriageway (not in restricted lane)". "With a motor vehicle" means another vehicle in
the collision of a type other than 1 "Pedal cycle" or 22; "alone" means no other vehicle.
KSI is `casualty_severity` 1 or 2.

| Riders | Footway: KSI / hurt (killed) | Carriageway: KSI / hurt (killed) |
|---|---:|---:|
| All | 44 / 204 (7) | 304 / 1,047 (45) |
| With a motor vehicle | 25 / 146 (4) | 271 / 977 (40) |
| Alone | 16 / 48 (3) | 32 / 65 (5) |

With a motor vehicle, footway against carriageway, the KSI odds ratio is 0.54 (0.34–0.85)
crude (Woolf interval) and 0.55 (0.35–0.86) Mantel–Haenszel over speed limit × daylight or
not, with Robins–Breslow–Greenland intervals. The reader computed both.

## Pedestrians hurt by a mobility scooter

251 pedestrian casualties were joined to a mobility scooter as the vehicle involved. 183 were
on the footway or verge; the scooter was on the footway in 167. One was killed and 85
seriously injured. 247 were of known age, with a median of 64; 70 were 75 or over.

## Defects noticed

- **No exposure.** Nothing counts scooters, riders, trips or distance; the Thoreau review's
  estimate of 350,000 in use is not from these files. These are counts, not risks.
- **Public roads only, police-reported.** A fall on a pavement with no other party, or a
  collision with a pedestrian that nobody reported to the police, is unlikely to be here.
  The 124 one-vehicle cases are therefore probably a small fraction of scooter falls.
- **Ages.** `age_of_casualty` 75 or over is used here, not the age band, so these counts do
  not match the "Over 75" band used in the
  [private drive entry](dft-stats19-2021-2025-private-drive-pedestrians.md).
- **Severity recording changed.** Only fatal and total counts are compared, as in the
  companion entries.
