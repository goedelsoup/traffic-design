---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, pedestrian casualties crossing in the zig-zag lines of a crossing"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, whose location was coded as crossing in the zig-zag approach or exit lines, against those on the crossing facility or crossing elsewhere within 50 m; by masking by a stationary vehicle, fatality, child share, crossing type and the striking vehicle's manoeuvre."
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

Every pedestrian casualty row's `pedestrian_location`, `pedestrian_movement`,
`casualty_severity` and `age_of_casualty`; the collision's `pedestrian_crossing` and
`junction_detail`; the striking vehicle's `vehicle_manoeuvre`, joined by `collision_index`
and `vehicle_reference`. Pedestrians are casualty class 3. Counts are this catalog's own
tally.

Code labels, from the data guide, sheet `2024_code_list`:
- `pedestrian_location` 1 "Crossing on pedestrian crossing facility"; 2 "Crossing in zig-zag
  approach lines"; 3 "Crossing in zig-zag exit lines"; 4 "Crossing elsewhere within 50m. of
  pedestrian crossing".
- `pedestrian_movement` 2 "Crossing from nearside - masked by parked or stationary vehicle"; 4
  "Crossing from offside - masked by  parked or stationary vehicle" (double space in the
  guide); 6 "In carriageway, stationary - not crossing  (standing or playing) - masked by
  parked or stationary vehicle". Together called masked here.
- `pedestrian_crossing` 13 "Zebra crossing"; 14 "Pedestrian light crossing (pelican or puffin
  or toucan or similar)"; 15 "Pedestrian phase at traffic signal".
- `junction_detail` 0 "Not at junction or within 20 metres".
- `vehicle_manoeuvre` 19 "Going ahead"; 5 "Moving off"; 14 "Overtaking stationary vehicle on
  its offside".

## Pedestrian casualties by location

| | On the crossing (1) | Zig-zag approach (2) | Zig-zag exit (3) | Elsewhere within 50 m (4) |
|---|---:|---:|---:|---:|
| Pedestrian casualties | 15,540 | 355 | 187 | 5,473 |
| Masked (movement 2, 4, 6) | 843 | 39 | 15 | 838 |
| Fatal | 225 | 9 | 4 | 122 |
| Of known age | 15,307 | 350 | 186 | 5,386 |
| Under 16 | 3,630 | 100 | 50 | 1,247 |
| Not at a junction (junction_detail 0) | 5,988 | 169 | 80 | 2,042 |
| At a Zebra (13) | 4,768 | 155 | 67 | 897 |
| At a light crossing (14) | 4,528 | 140 | 86 | 1,961 |

**Striking vehicle's manoeuvre, zig-zag approach (2).** Going ahead 236, moving off 37,
unknown 22, slowing or stopping 16, overtaking a stationary vehicle on its offside 10,
turning right 9. **Zig-zag exit (3).** Going ahead 119, unknown 19, moving off 18, slowing or
stopping 8, turning right 5, reversing 4.

All 94,398 pedestrian casualties in the files are the base; the four locations above hold
21,555 of them.

## Defects noticed

- **No exposure.** Nothing counts crossings, zig-zag areas, people crossing in them or
  vehicles passing. These are shares of casualties, not risks.
- **Approach and exit are not defined in the guide.** The labels say "approach" and "exit"
  but not relative to which vehicle or direction of travel.
- **Zig-zags are not confirmed present.** A location code of 2 or 3 is the officer's
  description; the files do not record whether the crossing had zig-zag markings, how many
  marks, or how long the area was.
- **Location 4 overlaps.** "Elsewhere within 50m" can include the zig-zag area if the officer
  chose code 4 rather than 2 or 3.
- **Crossing type is converted for 2021–2023**, as noted in the
  [midblock crossing entry](dft-stats19-2021-2025-midblock-crossing-pedestrian-location.md).
