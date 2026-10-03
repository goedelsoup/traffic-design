---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, pedestrians hit by a car in single-vehicle collisions, by the car's propulsion"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, in collisions involving one car and no other vehicle, by the car's propulsion code (petrol, diesel, electric, hybrid electric) and age; killed or seriously injured shares and odds ratios stratified by speed limit, urban or rural area, light and pedestrian age band, and then vehicle age."
type: dataset
obtained: true
retrieved: 2026-10-03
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
[pedestrian casualties in the zig-zag lines](dft-stats19-2021-2025-zig-zag-pedestrians.md),
whose scope statement ("personal injury collisions on public roads that are reported to the
police") applies here too. It covers later years than the 2019–2022 severity model in
[Wadud 2025](wadud-2025.md).

## What was read

Collisions with `number_of_vehicles` 1, and in them every pedestrian casualty
(`casualty_class` 3), joined by `collision_index` and `vehicle_reference` to a vehicle row
with `vehicle_type` 9 "Car" and `propulsion_code` 1 "Petrol", 2 "Heavy oil" (diesel here), 3
"Electric" or 8 "Hybrid electric". Other propulsion codes were left out. Also read: the
collision's `speed_limit`, `urban_or_rural_area`, `light_conditions` (1 "Daylight" against
all others) and year; the casualty's `age_of_casualty` (banded 0–15, 16–64, 65+, unknown)
and `casualty_severity`, with killed or seriously injured (KSI) as 1 or 2; the vehicle's
`age_of_vehicle` (0–3, 4–7, 8 and over, unknown) and `generic_make_model`. Labels are from
the data guide, sheet `2024_code_list`. Counts are this catalog's own tally.

## Severity by propulsion

| Car | Pedestrian casualties | KSI | KSI share | Killed |
|---|---:|---:|---:|---:|
| Electric | 1,529 | 441 | 28.8% | 15 |
| Hybrid electric | 4,655 | 1,332 | 28.6% | 55 |
| Petrol | 26,684 | 8,670 | 32.5% | 482 |
| Diesel | 16,011 | 5,373 | 33.6% | 352 |

Electric cases by year: 79, 204, 305, 391 and 550 for 2021 to 2025.

The reader computed Mantel–Haenszel odds ratios against petrol and diesel together, with
Robins–Breslow–Greenland 95% intervals:
- Strata speed limit × urban or rural × light × pedestrian age band: electric KSI 0.86
  (0.77–0.97); hybrid KSI 0.86 (0.80–0.92); electric killed 0.52 (0.31–0.88). Electric KSI,
  2023–2025 only (1,246 electric): 0.83 (0.73–0.94).
- Adding vehicle age band to those strata: electric KSI 0.87 (0.77–0.99); hybrid 0.86
  (0.80–0.92); electric killed 0.49 (0.28–0.85).

Vehicle age: electric 801 aged 0–3, 150 aged 4–7, 28 aged 8 or more, 550 unknown; petrol
3,367, 5,078, 12,831 and 5,408. KSI over casualties among cars aged 0–3: electric 229 /
801, hybrid 398 / 1,353, petrol 1,052 / 3,367, diesel 313 / 996.

Most frequent electric models: Nissan Leaf 168, Tesla Model 3 110, Kia Niro 92, Tesla Model
Y 70, MG ZS 66, Renault Zoe 62.

## Defects noticed

- **No mass.** The files record no kerb weight, so "heavier" cannot be tested directly; the
  comparison is of propulsion classes.
- **Death given an injury.** These are shares of injured pedestrians, not rates per mile or
  per pedestrian.
- **Unmeasured differences.** Driver, use (taxi and private hire), travel speed within a
  limit, and safety equipment such as automatic braking are not held equal; vehicle age
  stands in for the last only roughly, and is unknown for 550 electric cars.
- **Severity is the police record.** The KSI split uses `casualty_severity`, not the adjusted
  severity columns.
- **Converted codes.** For 2021–2023 fields are converted to the 2024 specification.
