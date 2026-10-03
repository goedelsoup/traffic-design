---
name: "Department for Transport — road safety open data (STATS19), collision, vehicle and casualty files 2021–2025, two-vehicle collisions with a vehicle making a U-turn"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025, between two vehicles where exactly one was making a U-turn, set against those where exactly one was turning right; the other vehicle's type and manoeuvre, points of impact, severity, road type, speed limit and area."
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
[crossing type and darkness](dft-stats19-2021-2025-crossing-type-darkness.md).

**What was read:** every vehicle row's `vehicle_manoeuvre`, `vehicle_type`,
`first_point_of_impact` and `vehicle_reference`; every collision row's `number_of_vehicles`
(by counting vehicle rows), `collision_severity`, `road_type`, `speed_limit` and
`urban_or_rural_area`; every casualty row's `vehicle_reference`, `casualty_class` and
`casualty_severity`. Counts are by this catalog's own tally.

Code labels, from the data guide, sheet 1: `vehicle_manoeuvre` 6 "U-turn", 9 "Turning right",
13 "Over taking moving vehicle on its offside", 14 "Overtaking stationary vehicle on its
offside", 15 "Overtaking on nearside (passengers side nearest kerb)", 19 "Going ahead".
`first_point_of_impact` 1 "Front", 2 "Back", 3 "Offside", 4 "Nearside", 0 "Did not impact".
Motorcycles are `vehicle_type` 2, 3, 4, 5, 23 and 97; 1 "Pedal cycle"; 8 "Taxi/Private hire
car"; 9 "Car". `road_type` 3 "Dual carriageway", 6 "Single carriageway".

The set: collisions with exactly two vehicle rows, exactly one of them coded with the
manoeuvre. U-turn: 6,180 vehicle rows were coded 6, in 6,151 collisions; 5,287 collisions
meet the two-vehicle test. Turning right: 61,843 collisions meet it.

| 2021–2025, two vehicles | U-turn (6) | Turning right (9) |
|---|---:|---:|
| Collisions | 5,287 | 61,843 |
| Killed or serious (fatal / serious) | 1,358, 25.7% (39 / 1,319) | 15,985, 25.8% (491 / 15,494) |
| Turning vehicle a car / taxi or private hire car | 4,165 / 344 (6.5%) | 49,895 / 986 (1.6%) |
| Other vehicle a motorcycle | 2,212 (41.8%) | 15,854 (25.6%) |
| Other vehicle a car | 1,868 (35.3%) | 30,136 (48.7%) |
| Other vehicle a pedal cycle | 828 (15.7%) | 10,759 (17.4%) |
| Single / dual carriageway | 4,300 / 728 (13.8%) | 51,305 / 5,972 (9.7%) |
| 20 / 30 mph limit | 1,237 (23.4%) / 2,741 | 8,577 (13.9%) / 37,596 |
| Urban | 4,008 (75.8%) | 44,389 (71.8%) |

Where the other vehicle was a motorcycle:

| | U-turn | Turning right |
|---|---:|---:|
| Collisions | 2,212 | 15,854 |
| Killed or serious collisions | 756 (34.2%) | 6,443 (40.6%) |
| Motorcycle going ahead (19) | 1,410 | 11,050 |
| Motorcycle overtaking (13, 14, 15) | 640 (28.9%) | 3,736 (23.6%) |
| Turning vehicle's first impact front / offside / nearside | 552 (25.0%) / 1,118 (50.5%) / 303 | 6,315 (39.8%) / 5,327 (33.6%) / 2,757 |
| Motorcycle's first impact front | 1,658 | 11,405 |
| Rider casualties fatal / serious / slight | 27 / 709 / 1,442 | 287 / 5,959 / 9,118 |

**Junction split** (read 2026-10-03). The collision file's `junction_detail` (0 "Not at
junction or within 20 metres", 13 "T or staggered junction", 16 "Crossroads", 17 "Junction
with more than four arms (not roundabout)", 18 "Using private drive or entrance", 19 "Other
junction", 99 unknown, -1 missing) and the turning vehicle's `junction_location` (0 "Not at
or within 20 metres of junction", 1 "Approaching junction or waiting/parked at junction
approach", 8 "Mid Junction - on roundabout or on main road") were read for the same sets.

| | U-turn | Turning right |
|---|---:|---:|
| `junction_detail` 0 (not at or within 20 m) | 2,978 (56.3%) | 8,802 (14.2%) |
| T or staggered / crossroads / other / 4+ arms / private drive | 1,319 / 298 / 396 / 109 / 98 | 33,058 / 8,884 / 5,321 / 1,438 / 3,022 |
| Missing or unknown | 89 | 1,318 |
| Turner's `junction_location` 0 / 1 / 8 | 2,742 / 893 / 793 | 5,169 / 11,506 / 17,409 |

U-turn collisions with a known `junction_detail`, split at 0 against any junction:

| | Not at a junction | At a junction (incl. private drive) |
|---|---:|---:|
| Collisions | 2,978 | 2,220 |
| Killed or serious | 830 (27.9%) | 513 (23.1%) |
| Other vehicle a motorcycle | 1,285 (43.1%) | 904 (40.7%) |
| Of those, turner's first impact offside | 709 (55.2%) | 403 (44.6%) |

For right turns the motorcycle share was 1,919 of 8,802 (21.8%) away from junctions and
13,767 of 51,723 (26.6%) at them.

By collision year, vehicle rows coded U-turn numbered 1,289, 1,280, 1,236, 1,168 and 1,207
for 2021 to 2025. The older field `vehicle_manoeuvre_historic` carried code 6 on 4,517 of them
and was missing (-1) on 1,663.

## Defects noticed

- **No exposure.** No count of U-turns or right turns made, so the shares compare crash mixes,
  not risks.
- **Two-vehicle set only.** Collisions with three or more vehicles, single-vehicle ones and
  those where both vehicles were coded with the manoeuvre are left out.
- **Rider casualties only.** The rider row is matched by vehicle reference and casualty class
  "Driver or rider"; pillion passengers are not counted.
- **Junction coding is by 20 m.** "Not at junction" means more than 20 m from one; a U-turn
  just past a side road counts as at a junction. Roundabout codes do not appear in this set.
