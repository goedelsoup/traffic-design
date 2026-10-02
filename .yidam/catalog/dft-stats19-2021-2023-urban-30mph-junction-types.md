---
name: "Department for Transport — road safety open data (STATS19), collision and casualty files 2021–2023, urban 30 mph mini-roundabouts, roundabouts and give-way T-junctions"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2023, on urban roads with a 30 mph limit, at mini-roundabouts, roundabouts and give-way or uncontrolled T or staggered junctions as coded in the historic junction field; collision severity and casualties by road-user type."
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
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision and casualty files for the
last 5 years; the same release as
[pedestrians by vehicle type](dft-stats19-2021-2025-pedestrians-by-vehicle-type.md).

**What was read:** collision rows for 2021–2023 with `urban_or_rural_area` 1 "Urban" and
`speed_limit` 30, by `junction_detail_historic` code 1 "Roundabout", 2 "Mini-roundabout" or
3 "T or staggered junction"; the T-junctions are further limited to `junction_control` 4
"Give way or uncontrolled". Casualties are those in the selected collisions, by
`casualty_type`. Counts are by this catalog's own tally.

Why 2021–2023 only: the guide labels `junction_detail_historic` as "data collected in the 2011
STATS19 specification (or earlier)", and the new `junction_detail` field, "New field added
with the 2024 data", has no roundabout code. Rows with the historic field missing (-1) number
3 in 2021–2023, but 59,602 in 2024 and 87,871 in 2025.

| Urban, 30 mph, 2021–2023 | Mini-roundabout | Roundabout | Give-way T or staggered |
|---|---:|---:|---:|
| Collisions | 3,165 | 9,993 | 40,439 |
| Fatal | 15 (0.47%) | 39 (0.39%) | 317 (0.78%) |
| Fatal or serious, as recorded | 560 (17.7%) | 1,583 (15.8%) | 8,945 (22.1%) |
| Casualties | 3,837 | 11,883 | 48,401 |
| Pedal cyclists | 796 (20.7%) | 2,619 (22.0%) | 8,437 (17.4%) |
| Pedestrians | 443 (11.5%) | 950 (8.0%) | 9,008 (18.6%) |
| Motorcyclists (types 2–5, 23, 97) | 431 (11.2%) | 1,409 (11.9%) | 7,187 (14.8%) |

The mean of `collision_adjusted_severity_serious`, the DfT's adjusted probability of a
serious collision, was 18.0%, 16.5% and 22.5% respectively.

## Defects noticed

- **No exposure.** There is no count of junctions or of traffic through them, so these are
  shares within each junction type, not rates.
- **No arm count.** STATS19 does not record how many arms a junction has, so 3-arm and 4-arm
  mini-roundabouts are pooled.
- **Coding change.** The roundabout codes disappear from new records in 2024, so the series
  cannot be extended past 2023 from this field.
- **Severity reporting.** Serious-injury recording varies by police reporting system; the
  adjusted column is given alongside.
