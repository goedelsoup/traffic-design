---
name: "Department for Transport — road safety open data (STATS19), collision, vehicle and casualty files 2021–2025, pedal cycles recorded on the footway"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025, involving a pedal cycle whose recorded location was the footway (pavement), compared with pedal cycles on the main carriageway; rider age, collisions with pedestrians only, the other vehicle's manoeuvre and junction location, and casualty severity."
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
    description: open dataset data guide 2025 (code lists and the historic-to-2024 code mapping), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
for the last 5 years; the same release as
[flooded surface](dft-stats19-2021-2025-flooded-surface.md).

**What was read:** every vehicle row with `vehicle_type` 1 ("Pedal cycle"), its
`vehicle_location_restricted_lane`, `vehicle_manoeuvre`, `junction_location` and
`age_of_driver`; the other vehicle in two-vehicle collisions; the collision's
`number_of_vehicles` count of vehicle rows, `urban_or_rural_area` and `speed_limit`; and the
casualty rows of the same collisions. Counts are by this catalog's own tally.

Code labels, from the data guide. `vehicle_location_restricted_lane` 9 "Footway (pavement)",
0 "On main carriageway (not in restricted lane)", 5 "Cycleway or shared use footway (not part
of main carriageway)", 4 "Cycle lane (on main carriageway)", 99 "unknown (self reported)".
Sheet 2 maps the historic field's code 9 "Footway (pavement)" to the 2024 field's code 9, so the
footway code is the same before and after the 2024 specification. `vehicle_manoeuvre` 1
"Reversing", 5 "Moving off", 7 "Turning left", 9 "Turning right", 19 "Going ahead".
`junction_location` 0 "Not at or within 20 metres of junction", 5 "Leaving main road", 6
"Entering main road". `pedestrian_location` 6 "On footway or verge". `casualty_class` 3
"Pedestrian".

Pedal cycles by location, 2021–2025: main carriageway 59,509; unknown (99) 12,205; cycle lane
3,581; footway 3,040; cycleway or shared use footway 1,235; missing 1,181; other codes 735; all
81,486. Footway cycles by year, 2021 to 2025: 610, 526, 560, 622, 722.

| 2021–2025, pedal cycles | Footway (9) | Main carriageway (0) |
|---|---:|---:|
| Cycles | 3,040 | 59,509 |
| Rider under 16, of known age | 810 of 2,708 (29.9%) | 6,751 of 57,385 (11.8%) |
| Cycle the only vehicle | 654 (21.5%) | 3,187 (5.4%) |
| Cycle the only vehicle, a pedestrian injured | 457 (15.0%) | 1,226 (2.1%) |
| Two vehicles | 2,303 (75.8%) | 54,168 (91.0%) |
| Cycle not at or within 20 m of a junction | 1,252 (41.2%) | 17,602 (29.6%) |
| Cycle going ahead | 2,584 (85.0%) | 45,269 (76.1%) |
| Urban | 2,719 (89.4%) | 47,547 (79.9%) |
| 20 or 30 mph limit | 2,805 (92.3%) | 51,148 (86.0%) |
| Rider casualties, killed or serious | 630 of 2,518 (25.0%) | 15,848 of 57,363 (27.6%) |
| Rider casualties, fatal | 22 | 405 |
| Pedestrian casualties in the same collisions | 508 | 1,498 |
| … of which killed or serious | 172 (33.9%) | 510 (34.0%) |

The other vehicle in two-vehicle collisions, as a share of two-vehicle collisions (2,303 and
54,168):

| Other vehicle | Footway cycle | Carriageway cycle |
|---|---:|---:|
| A car (type 9) | 1,813 (78.7%) | 43,472 (80.3%) |
| Reversing (1) | 138 (6.0%) | 655 (1.2%) |
| Moving off (5) | 327 (14.2%) | 5,390 (10.0%) |
| Turning left (7) | 332 (14.4%) | 5,474 (10.1%) |
| Turning right (9) | 252 (10.9%) | 10,151 (18.7%) |
| Going ahead (19) | 735 (31.9%) | 21,191 (39.1%) |
| Entering main road (junction location 6) | 358 (15.5%) | 4,422 (8.2%) |
| Leaving main road (junction location 5) | 158 (6.9%) | 3,165 (5.8%) |

Pedestrian casualties in collisions where a footway cycle was the only vehicle: 470, of whom
406 were recorded "On footway or verge". Their age bands: 0–5, 41; 6–10, 32; 11–15, 20; 16–55,
180; 56–65, 78; 66–75, 62; over 75, 45; missing, 12. For carriageway cycles alone with a
pedestrian, 1,251 pedestrian casualties, 118 of them on the footway or verge.

## Cyclist rider casualties by age, alone or not

A later reading took every casualty with `casualty_type` 1 (cyclist) and `casualty_class` 1
"Driver or rider", 77,343, of whom 2,439 had `age_of_casualty` missing. "Alone" means the
collision had one vehicle row and no pedestrian casualty. Its own vehicle's
`vehicle_manoeuvre` was joined by `vehicle_reference`.

| Rider age | Rider casualties | Alone | Fatal, alone | Fatal, with another party | Killed or serious, alone |
|---|---:|---:|---:|---:|---:|
| 25–59 | 47,091 | 1,789 (3.8%) | 22 | 199 | 880 |
| 60–69 | 5,350 | 350 (6.5%) | — | — | — |
| 70 and over | 2,362 | 199 (8.4%) | 25 | 77 | 139 |

Manoeuvre of the lone rider, 25–59 against 70 and over: 19 "Going ahead" 1,177 and 167; 99
"unknown (self reported)" 388 and 5; turning right (9) 51 and 8; slowing or stopping (4) 43
and 8; turning left (7) 40 and 4; moving off (5) 30 and 3. Across all lone riders of these
ages, 426 of 2,338 had the manoeuvre 99 or missing.

Computed here (Woolf intervals; Mantel–Haenszel across urban or rural by 20–30 mph or not):
odds of a rider casualty being alone, 70 and over against 25–59, 2.33 (2.00–2.71), adjusted
1.87 (1.60–2.19); 60–69, 1.77 (1.57–2.00), adjusted 1.49 (1.32–1.68). Among lone riders,
odds of a low-speed manoeuvre (codes 3–10 except going ahead: waiting, slowing, moving off,
turning) rather than going ahead, 70 and over against 25–59, 0.96 (0.61–1.52); 60–69, 0.94
(0.65–1.35).

## Doored in a cycle lane

A later reading took every pedal cycle with a known `hit_object_in_carriageway` (codes 99
"unknown (self reported)" and -1 dropped), coded 8 "Open door of vehicle" or not, by its
`vehicle_location_restricted_lane`. Hence 59,152 main-carriageway cycles here against
59,509 above.

| Location | Cycles | Hit an open door | Share |
|---|---:|---:|---:|
| Main carriageway (0) | 59,152 | 521 | 0.88% |
| Cycle lane on main carriageway (4) | 3,260 | 53 | 1.63% |
| Cycleway or shared use footway (5) | 1,199 | 7 | 0.58% |
| Bus lane (2) | 538 | 12 | 2.23% |
| Footway (9) | 3,000 | 9 | 0.30% |
| Unknown, self reported (99) | 380 | 201 | 52.9% |

Computed here (Woolf intervals; Mantel–Haenszel across speed limit by urban or rural by at a
junction or not), odds of a door strike, cycle lane against main carriageway: crude 1.86
(1.40–2.47), adjusted 1.59 (1.19–2.11). Not at or within 20 m of a junction, 29 of 835
(3.47%) against 309 of 23,911 (1.29%), 2.75 (1.87–4.05); at a junction 0.99% against 0.60%,
1.65 (1.08–2.52). Urban 30 mph, 33 of 1,726 (1.91%) against 209 of 31,830 (0.66%), 2.95
(2.04–4.27); urban 20 mph, 17 of 1,236 (1.38%) against 284 of 13,154 (2.16%), 0.63
(0.39–1.03). Doored riders killed or seriously injured: 18 of 53 (34.0%) in a cycle lane,
142 of 516 (27.5%) on the main carriageway. Cycle-lane cycles by year, 2021 to 2025: 626,
686, 638, 710, 921.

## Defects noticed

- **No exposure.** Nothing records how much cycling happens on footways, so these are crash
  mixes, not risks per kilometre ridden.
- **One location per vehicle.** The field gives one location; a rider leaving the footway into
  the carriageway, or crossing a side road from it, may be coded either way. The guide does not
  say at what moment the location is judged.
- **Unknown is large.** 15% of pedal cycles have location 99, more than four times the footway
  count.
- **Severity reporting is mixed.** Raw `casualty_severity` was used; police forces moved to
  injury-based reporting at different times, which raises the recorded serious share. Both
  groups are affected, but not necessarily equally.
- **Lone falls are mostly outside police data, and self-reports differ by age.** A cyclist
  who falls alone is recorded only if police attend or are told. Code 99 "unknown (self
  reported)" covers 22% of lone riders aged 25–59 but 3% of those 70 and over, so how riders
  of different ages reach the record is not the same.
- **Footway cycling unreported.** A footway rider who hits a pedestrian without injury, or who
  falls alone, is outside the data.
- **Door strikes hide in the unknown location.** Of 380 cycles with location 99 and a known
  object, 201 hit an open door; whether those riders were in a lane is not recorded. A
  location of 99 with a known object is itself odd, and the guide does not explain it.
- **No parking or lane geometry.** The record does not say whether a cycle lane ran beside
  parked cars, or how wide it was.
