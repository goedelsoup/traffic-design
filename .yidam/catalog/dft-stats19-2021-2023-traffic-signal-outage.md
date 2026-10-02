---
name: "Department for Transport — road safety open data (STATS19), 2021–2023, collisions recorded with an automatic traffic signal out"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2023, with special conditions at site coded 'Auto traffic signal - out', against collisions at junctions coded as signal-controlled with no special condition; junction type, coded control, severity, vehicles, area, light, police force and casualties by class and type."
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
[midblock crossings by pedestrian location](dft-stats19-2021-2025-midblock-crossing-pedestrian-location.md).

**What was read:** every collision row's `special_conditions_at_site` by year; for 2021–2023,
the `junction_detail`, `junction_control`, `collision_severity`, `number_of_vehicles`,
`urban_or_rural_area`, `light_conditions`, `speed_limit`, `pedestrian_crossing` and
`police_force` of the selected collisions; and the `casualty_class`, `casualty_type` and
`casualty_severity` of their casualties. Counts are by this catalog's own tally.

Code labels, from the data guide, sheet 1:
- `special_conditions_at_site` 0 "None"; 1 "Auto traffic signal - out"; 2 "Auto signal part
  defective"; -1 "Data missing or out of range"; 9 "unknown (self reported)".
- `junction_control` 2 "Auto traffic signal"; 4 "Give way or uncontrolled"; 1 "Authorised
  person".
- `junction_detail` 0 "Not at junction or within 20 metres"; 13 "T or staggered junction";
  16 "Crossroads"; 17 "Junction with more than four arms (not roundabout)"; 19 "Other
  junction". The guide marks this field "New field added with the 2024 data - data collected
  in or converted to the 2024 STATS19 specification".
- `pedestrian_crossing` 0 "No physical crossing facility within 50m".
- `police_force` 1 "Metropolitan Police".
- `casualty_class` 3 "Pedestrian"; `casualty_type` 1 "Cyclist".

## Why only 2021–2023

| Year | Collisions | Signal out (1) | Field missing (-1) |
|---|---:|---:|---:|
| 2021 | 101,087 | 319 | 351 (0.3%) |
| 2022 | 106,004 | 297 | 746 (0.7%) |
| 2023 | 104,258 | 297 | 3,116 (3.0%) |
| 2024 | 100,927 | 134 | 59,299 (58.8%) |
| 2025 | 101,525 | 34 | 87,858 (86.5%) |

From 2024 the field is mostly missing, so 2024–2025 are left out of every figure below.

## Signal out, 2021–2023

913 collisions; 150 more were coded "Auto signal part defective". Of the 913:
- not at a junction or within 20 m: 348 (38.1%), against 4,117 of 32,183 (12.8%) collisions
  at junction-control 2 with no special condition;
- not at a junction and no crossing facility within 50 m: 251 (27.5%);
- Metropolitan Police: 330 (36.1%), against 69,059 of all 311,349 collisions (22.2%).

## At junctions: signal out against working signals

Junction types 13, 16, 17 and 19. "Working" is `junction_control` 2 with
`special_conditions_at_site` 0.

| | Signal out | of which coded control 2 | Working signals |
|---|---:|---:|---:|
| Collisions | 539 | 311 | 27,384 |
| Coded give way or uncontrolled (4) | 205 (38.0%) | — | — |
| T or staggered (13) | 255 (47.3%) | 98 (31.5%) | 9,320 (34.0%) |
| Crossroads (16) | 185 (34.3%) | 157 (50.5%) | 12,763 (46.6%) |
| Killed or seriously injured | 96 (17.8%) | 46 (14.8%) | 5,598 (20.4%) |
| Fatal | 3 | — | 238 |
| Single vehicle | 114 (21.2%) | 53 (17.0%) | 6,618 (24.2%) |
| Rural | 83 (15.4%) | — | 1,796 (6.6%) |
| Dark (light codes 4–7) | 163 (30.2%) | — | 9,338 (34.1%) |

Of the 255 T-junction outage collisions, 142 were coded give way or uncontrolled and 98
signal-controlled.

**Casualties at junctions**

| | Signal out | of which coded control 2 | Working signals |
|---|---:|---:|---:|
| Casualties | 683 | 404 | 34,728 |
| Pedestrians | 92 (13.5%) | 44 (10.9%) | 5,269 (15.2%) |
| Pedestrians killed or seriously injured | 22 of 92 (23.9%) | 9 of 44 | 1,795 of 5,269 (34.1%) |
| Cyclists | 84 (12.3%) | — | 4,964 (14.3%) |
| All killed or seriously injured | 101 (14.8%) | — | 5,978 (17.2%) |

## Defects

- **No exposure.** Nothing records how many signals failed, for how long, or how much traffic
  passed while they were out. These are shares of collisions, not risks. [verified]
- **Who controlled the junction is unclear.** 205 junction outage collisions are coded give
  way or uncontrolled, and the files do not say whether that describes the junction's normal
  control or the state at the time. [verified]
- **Midblock records are unexplained.** 251 outage collisions were away from any junction and
  any crossing facility. What signal was out there is not recorded. [verified] Portable
  signals at road works are one possibility. [inference]
- **Recording varies by force.** One force supplied over a third of the records. [verified]
  Whether that reflects more outages or a different habit of coding is not known. [open]
- **No outage cause, duration or police presence** is recorded, nor whether an officer was
  directing traffic. [verified]
- **Small numbers.** The pedestrian severity comparison rests on 92 casualties. [verified]
