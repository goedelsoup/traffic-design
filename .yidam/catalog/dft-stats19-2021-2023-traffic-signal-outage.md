---
name: "Department for Transport — road safety open data (STATS19), 2021–2023, collisions recorded with an automatic traffic signal out"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2023, with special conditions at site coded 'Auto traffic signal - out', against collisions at junctions coded as signal-controlled with no special condition; junction type, coded control, severity, vehicles, area, light, police force, crossing facility, road classes and casualties by class and type."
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
`police_force` of the selected collisions, and later `did_police_officer_attend_scene_of_accident`; and the `casualty_class`, `casualty_type` and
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

**Outage collisions coded give way, against both kinds of junction** (read 2026-10-03). Same
junction types and years. Adds `first_road_class` and `second_road_class` (1 "Motorway", 2
"A(M)", 3 "A", 4 "B", 5 "C", 6 "Unclassified"; here 1–3 count as A-class and the rest as minor)
and `pedestrian_crossing` 15 "Pedestrian phase at traffic signal". "Ordinary give way" is
`junction_control` 4 with `special_conditions_at_site` 0.

| | Signal out, coded give way (4) | Working signals | Ordinary give way |
|---|---:|---:|---:|
| Collisions | 205 | 27,384 | 98,607 |
| Pedestrian phase at traffic signal (15) | 17 (8.3%) | 13,646 (49.8%) | 2,448 (2.5%) |
| No crossing facility within 50 m (0) | 140 (68.3%) | 6,529 (23.8%) | 79,872 (81.0%) |
| Both roads minor | 109 (53.2%) | 6,209 (22.7%) | 58,443 (59.3%) |
| Both roads A-class | 17 (8.3%) | 6,851 (25.0%) | 2,733 (2.8%) |
| T or staggered (13) | 142 (69.3%) | 9,320 (34.0%) | 70,519 (71.5%) |
| Urban (1) | 161 (78.5%) | 25,585 (93.4%) | 75,248 (76.3%) |

The historic facility field `pedestrian_crossing_physical_facilities_historic` 5 (the older
pedestrian-phase code) gives 18, 14,487 and 2,638.

**Police attendance** (read 2026-10-03). `did_police_officer_attend_scene_of_accident`: 1
"Yes"; 2 "No"; 3 "No - accident was reported using a self completion  form (self rep only)";
-1 "Data missing or out of range" (data guide, sheet 1). Same selection as the tables above,
coded control 2:

| | Signal out | Working signals |
|---|---:|---:|
| Officer attended (1) | 236 of 311 (75.9%) | 19,012 of 27,384 (69.4%) |
| Not attended (2) / self-reported (3) | 29 / 46 | 3,185 / 5,187 |
| Killed or seriously injured, attended | 34 of 236 (14.4%) | 4,712 of 19,012 (24.8%) |
| Killed or seriously injured, not attended or self-reported | 12 of 75 (16.0%) | 886 of 8,372 (10.6%) |
| Killed or seriously injured, Metropolitan Police | 17 of 128 (13.3%) | 1,939 of 11,134 (17.4%) |
| Killed or seriously injured, other forces | 29 of 183 (15.8%) | 3,659 of 16,250 (22.5%) |

No collisions in the selection had the field missing.

**Attendance by reporting system** (read 2026-10-04). Odds ratios for a collision killing or
seriously injuring someone, outage against working signals, Mantel–Haenszel over
`collision_injury_based` (0 and 1), with 95% intervals:

| | Outage KSI / not, by injury-based 0 and 1 | Working KSI / not, 0 and 1 | MH OR |
|---|---|---|---:|
| Officer attended | 15 / 131; 19 / 71 | 2,573 / 9,185; 2,139 / 5,115 | 0.51 (0.35–0.73) |
| Not attended or self-reported | 7 / 53; 5 / 10 | 368 / 4,703; 518 / 2,783 | 1.98 (1.05–3.73) |
| All | 22 / 184; 24 / 81 | 2,941 / 13,888; 2,657 / 7,898 | 0.69 (0.50–0.94) |

The ratio of the crude attended and unattended odds ratios is 0.32 (0.15–0.65), from 0.51
and 1.61. Over the four strata of attendance by reporting system the MH OR is 0.65
(0.48–0.89). All 128 Metropolitan Police outage collisions were in the non-injury-based
stratum. Computed by the reader from the cached files.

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
- **No outage cause or duration** is recorded, nor whether an officer was directing traffic.
  Whether an officer attended the scene is recorded; an earlier reading of this entry said it
  was not. [verified]
- **Small numbers.** The pedestrian severity comparison rests on 92 casualties. [verified]
