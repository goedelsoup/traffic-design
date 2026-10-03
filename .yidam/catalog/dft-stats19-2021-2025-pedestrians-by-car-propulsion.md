---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, pedestrians hit by a car in single-vehicle collisions, by the car's propulsion"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, in collisions involving one car and no other vehicle, by the car's propulsion code (petrol, diesel, electric, hybrid electric) and age; killed or seriously injured shares and odds ratios stratified by speed limit, urban or rural area, light and pedestrian age band, and then vehicle age; electric against combustion versions of the same model."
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

## Within the same model

A later reading kept only models recorded under one `generic_make_model` both as electric
(code 3) and as petrol or diesel (1, 2), with at least 10 pedestrian casualties each way; the
redacted label and the unknown code −1 were left out. Nine models qualified. KSI / casualties
/ killed, electric then petrol or diesel:

| Model | Electric | Petrol or diesel |
|---|---|---|
| Fiat 500 | 5 / 15 / 0 | 142 / 411 / 5 |
| Hyundai Kona | 5 / 24 / 0 | 4 / 21 / 0 |
| MG ZS | 19 / 66 / 0 | 31 / 85 / 0 |
| Mini Cooper | 6 / 19 / 0 | 143 / 403 / 7 |
| Peugeot 2008 | 10 / 25 / 0 | 63 / 236 / 6 |
| Peugeot 208 | 5 / 19 / 0 | 110 / 317 / 3 |
| Vauxhall Corsa | 9 / 26 / 0 | 545 / 1,669 / 32 |
| Vauxhall Mokka | 4 / 24 / 0 | 134 / 415 / 7 |
| Volkswagen Golf | 7 / 13 / 1 | 536 / 1,455 / 34 |
| All nine | 70 / 231 / 1 | 1,708 / 5,012 / 94 |

Mantel–Haenszel odds ratios, electric against petrol or diesel, Robins–Breslow–Greenland 95%
intervals:
- KSI, crude over the nine: 0.84 (0.63–1.12). Stratified by model: 0.93 (0.68–1.27). By model
  × speed limit × urban or rural: 0.94 (0.68–1.30). Adding light and pedestrian age band:
  1.00 (0.71–1.42).
- Killed, stratified by model: 0.41 (0.06–2.89); by model × limit × area × light × age: 0.64
  (0.06–6.85).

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
- **A model name is not one car.** `generic_make_model` does not give the generation, body or
  battery, so an electric and a combustion "Corsa" may differ in more than propulsion; and
  the files give no weight for either.
- **Converted codes.** For 2021–2023 fields are converted to the 2024 specification.
