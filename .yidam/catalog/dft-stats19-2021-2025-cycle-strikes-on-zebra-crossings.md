---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, pedestrians struck by pedal cycles on Zebra crossings"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, crossing on a Zebra crossing and struck by a pedal cycle, against those struck by a car or taxi on a Zebra and those struck by a cycle with no crossing facility within 50 m: counts, severity, and where and when they were recorded."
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
[ridden horses](dft-stats19-2021-2025-ridden-horses.md), whose scope statement applies here
too.

## What was read

Pedestrian casualties (`casualty_type` 0) joined to the vehicle that struck them by
`vehicle_reference`. Striking vehicle: `vehicle_type` 1 "Pedal cycle", against 9 "Car" or 8
"Taxi/Private hire car". Crossing: `pedestrian_crossing` 13 "Zebra crossing", or, where that
field is missing, `pedestrian_crossing_physical_facilities_historic` 1 "Zebra"; light crossing
14 or historic 4; signal phase 15 or historic 5; none, 0 "No physical crossing facility within
50m". "On the crossing" is `pedestrian_location` 1 "Crossing on pedestrian crossing
facility". Severity is `casualty_severity`; KSI is killed or seriously injured. Mantel–Haenszel
odds ratios are stratified by `collision_injury_based` and age band (0–15, 16–64, 65+,
unknown). Counts are this catalog's own tally.

## Counts

| Pedestrian, struck by | Casualties | KSI | Killed |
|---|---:|---:|---:|
| Cycle, on a Zebra | 131 | 33 (25.2%) | 0 |
| Car or taxi, on a Zebra | 3,964 | 865 (21.8%) | 16 |
| Cycle, no facility within 50 m | 1,228 | 430 (35.0%) | 5 |
| Cycle, on a light crossing | 239 | 75 (31.4%) | 0 |
| Cycle, on a signal-junction crossing | 271 | 85 (31.4%) | 0 |

- **Severity.** On a Zebra, cycle against car or taxi, KSI OR 1.31 (0.87–1.97). Cycle strikes,
  on a Zebra against no facility, 0.69 (0.45–1.05).
- **Share struck by a cycle.** Of pedestrians struck on each kind of crossing: Zebra 131 of
  4,768 (2.7%), light crossing 239 of 4,528 (5.3%), signal-junction crossing 271 of 3,729 (7.3%).
- **The 131.** Age 0–15: 24; 16–64: 92; 65+: 11; unknown 4. Urban 130. Metropolitan Police or
  City of London (`police_force` 1 or 48): 106. By year 2021–2025: 19, 27, 16, 22, 47. One
  vehicle in 127. The cycle's manoeuvre was 99 "unknown (self reported)" in 51. A cyclist was
  also a casualty in 12.

## Defects noticed

- **No exposure.** No count of cyclists or pedestrians using Zebras, so these are casualty
  counts, not rates per meeting.
- **Concentrated.** Four in five are in London, and 2025 holds over a third; the unknown
  self-reported manoeuvres suggest reporting changes play a part. How much is not known.
- **Two crossing fields.** The 2024 specification's `pedestrian_crossing` and the historic
  facility field are combined; collisions with neither are left out.
- **British Zebras.** Cyclists in Britain ride in the carriageway over a Zebra; the German
  layout in other nodes may differ.
