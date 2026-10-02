---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, collisions with a poor or defective road surface recorded"
description: "Police-recorded injury collisions in Great Britain, 2021–2025, whose carriageway hazard was coded 'Poor or defective road surface' (converted from 'Road surface defective' for earlier records): counts by year, urban or rural, number of vehicles, and casualties by road user type, fatality and single-vehicle collisions, against all collisions."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: collision file, last 5 years, as read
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

Department for Transport, *Road safety open data*, the collision and casualty files for the
last 5 years; the same release as
[pedestrian casualties by vehicle manoeuvre](dft-stats19-2021-2025-reversing-pedestrians.md),
whose scope statement ("personal injury collisions on public roads that are reported to the
police") applies here too.

## What was read

Every collision row's `carriageway_hazards`, `special_conditions_at_site`, `collision_year`,
`number_of_vehicles` and `urban_or_rural_area`; every casualty row's `casualty_type` and
`casualty_severity`, joined to its collision by `collision_index`. Counts are this catalog's
own tally.

Code labels, from the data guide:
- `carriageway_hazards` 21 "Poor or defective road surface". Sheet `2024_code_list` notes the
  field is "New field added with the 2024 data - data collected in or converted to the 2024
  STATS19 specification".
- Sheet `2011_to_2024_conversion` maps `special_conditions_at_site` 5 "Road surface
  defective" to `carriageway_hazards` 21.
- `urban_or_rural_area` 1 "Urban", 2 "Rural". `casualty_severity` 1 "Fatal".
- `casualty_type` 0 "Pedestrian"; 1 "Cyclist"; motorcycle riders and passengers 2, 3, 4, 5,
  23 ("Electric motorcycle rider or passenger") and 97; car and taxi occupants 8, 9.

## Collisions with a poor or defective road surface (carriageway_hazards 21)

| Year | All collisions | Hazard 21 | of which also special conditions 5 |
|---|---:|---:|---:|
| 2021 | 101,087 | 248 | 248 |
| 2022 | 106,004 | 224 | 224 |
| 2023 | 104,258 | 242 | 242 |
| 2024 | 100,927 | 331 | 93 |
| 2025 | 101,525 | 506 | 34 |

1,551 collisions in all: rural 964, urban 587. Of all 513,801 collisions, 168,429 were rural.
One vehicle 868, two 612, three 52.

## Casualties

| Casualty | Hazard 21 | of which fatal | of which single-vehicle | All collisions | of which fatal | of which single-vehicle |
|---|---:|---:|---:|---:|---:|---:|
| Cyclist | 300 | 5 | 116 | 77,741 | 450 | 3,271 |
| Motorcyclist | 494 | 5 | 325 | 81,166 | 1,701 | 12,608 |
| Car or taxi occupant | 887 | 10 | 401 | 354,843 | 3,510 | 56,165 |
| Pedestrian | 66 | 2 | 64 | 94,398 | 1,924 | 88,140 |
| Other | 135 | 1 | 72 | 44,673 | 448 | 10,500 |

1,882 casualties in hazard-21 collisions. Of the 300 cyclists, 182 were in urban collisions;
of all 77,741 cyclist casualties, 65,028. Cyclists in hazard-21 collisions by year: 62, 46,
52, 61, 79.

## Defects noticed

- **The coding changed in 2024.** Records for 2021–2023 were converted from "Road surface
  defective"; from 2024 most were collected under the new field. The rise from 242 in 2023 to
  506 in 2025 may be the new form drawing more answers rather than more defects.
- **It is the officer's judgement.** Nothing defines how poor a surface must be, or whether it
  contributed; it is recorded as present at the site.
- **Falls are undercounted.** Police data hold collisions on public roads that are reported
  to the police. A cyclist who falls alone at a pothole and is not attended by police is
  likely missing, and the files have no measure of how many.
- **No exposure.** Nothing counts defective road length or traffic over it. These are shares
  of casualties, not risks.
