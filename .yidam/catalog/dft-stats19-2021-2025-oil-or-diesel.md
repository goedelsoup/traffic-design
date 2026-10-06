---
name: "Department for Transport — road safety open data (STATS19), collision and casualty files 2021–2025, collisions with oil or diesel on the carriageway"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025, where oil or diesel was recorded as a carriageway hazard; year, severity, area, number of vehicles, speed limit, road type, weather and surface, and casualties by road user type, against all collisions, with mud on the carriageway alongside; the roundabout share with and without a two-wheeler involved."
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
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-last-5-years.csv
    description: vehicle file, last 5 years, read for vehicle type
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision and casualty files for the
last 5 years; the same release as
[defective road surface](dft-stats19-2021-2025-defective-road-surface.md), whose method this
entry follows.

## What was read

Every collision row's `carriageway_hazards`, `special_conditions_at_site`,
`road_surface_conditions`, `collision_year`, `collision_severity`, `number_of_vehicles`,
`urban_or_rural_area`, `speed_limit`, `road_type` and `weather_conditions`; every casualty
row's `casualty_type` and `casualty_severity`, joined to its collision by `collision_index`.
Counts are this catalog's own tally.

Code labels, from the data guide:
- `carriageway_hazards` 14 "Oil or diesel", 15 "Mud". Sheet `2024_code_list` notes the field
  is "New field added with the 2024 data - data collected in or converted to the 2024 STATS19
  specification".
- Sheet `2011_to_2024_conversion` maps `special_conditions_at_site` 6 "Oil or diesel" to
  `carriageway_hazards` 14, and 7 "Mud" to 15.
- `road_surface_conditions` also lists 6 "Oil or diesel" and 7 "Mud". No collision in these
  files carries either code.
- `road_surface_conditions` 1 "Dry", 2 "Wet or damp". `road_type` 1 "Roundabout", 6 "Single
  carriageway". `weather_conditions` 1 "Fine no high winds", 2 "Raining no high winds", 5
  "Raining + high winds". `urban_or_rural_area` 1 "Urban", 2 "Rural". `collision_severity`
  and `casualty_severity` 1 "Fatal", 2 "Serious", 3 "Slight".
- `casualty_type` 0 "Pedestrian"; 1 "Cyclist"; motorcycle riders and passengers 2, 3, 4, 5,
  23 and 97; car and taxi occupants 8, 9.

## Collisions with oil or diesel (carriageway_hazards 14)

| Year | All collisions | Hazard 14 | of which also special conditions 6 |
|---|---:|---:|---:|
| 2021 | 101,087 | 130 | 130 |
| 2022 | 106,004 | 122 | 122 |
| 2023 | 104,258 | 116 | 116 |
| 2024 | 100,927 | 124 | 42 |
| 2025 | 101,525 | 123 | 8 |

| | Hazard 14 | All collisions |
|---|---:|---:|
| Collisions | 615 | 513,801 |
| Fatal / serious / slight | 4 / 189 / 422 | 7,553 / 116,813 / 389,435 |
| Rural / urban | 359 / 256 | 168,429 / 345,314 |
| One vehicle / two / three or more | 338 / 230 / 47 | 150,641 / 317,917 / 45,243 |
| Roundabout | 74 | 31,178 |
| Single carriageway | 434 | 373,065 |
| Speed limit 30 / 60 mph | 216 / 180 | 267,325 / 62,703 |
| Fine no high winds | 360 | 413,632 |
| Raining, with or without high winds | 202 | 61,007 |
| Surface wet or damp | 391 | 120,572 |
| Surface dry | 215 | 374,268 |

## Surface by weather

A later reading cross-tabulated `weather_conditions` against `road_surface_conditions` 2
"Wet or damp". Weather codes from the data guide: 3 "Snowing no high winds", 4 "Fine + high
winds", 7 "Fog or mist", 8 "Other", 9 "Unknown", -1 "Data missing or out of range".

| Weather | Hazard 14 | of which wet or damp | All collisions | of which wet or damp |
|---|---:|---:|---:|---:|
| 1 Fine no high winds | 360 | 153 | 413,632 | 52,297 |
| 2 Raining no high winds | 184 | 182 | 55,834 | 53,468 |
| 3 Snowing no high winds | 2 | 1 | 1,791 | 480 |
| 4 Fine + high winds | 7 | 2 | 4,472 | 1,606 |
| 5 Raining + high winds | 18 | 18 | 5,173 | 4,856 |
| 7 Fog or mist | 4 | 4 | 2,128 | 1,415 |
| 8 Other | 31 | 26 | 15,955 | 5,101 |
| 9 Unknown | 8 | 5 | 14,566 | 1,293 |
| -1 Missing | 1 | 0 | 12 | 0 |

## Casualties

| Casualty | Hazard 14 | fatal | serious | single-vehicle | All collisions | fatal | serious | single-vehicle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cyclist | 35 | 2 | 16 | 16 | 77,741 | 450 | 19,053 | 3,271 |
| Motorcyclist | 251 | 1 | 86 | 187 | 81,166 | 1,701 | 26,011 | 12,608 |
| Car or taxi occupant | 424 | 1 | 81 | 138 | 354,843 | 3,510 | 48,848 | 56,165 |
| Pedestrian | 17 | 0 | 5 | 11 | 94,398 | 1,924 | 27,168 | 88,140 |
| Other | 83 | 0 | 12 | 14 | 44,673 | 448 | 7,931 | 10,500 |

810 casualties in hazard-14 collisions, of 652,821 in all. Motorcyclist casualties at a
roundabout: 50 of the 251 in hazard-14 collisions; 5,464 of all 81,166.

## Mud, for comparison (carriageway_hazards 15)

1,297 collisions: 6 fatal, 335 serious, 956 slight. Rural 1,137, urban 160. One vehicle 746.
Speed limit 60 mph 812. 1,665 casualties, of whom 338 motorcyclists (245 single-vehicle), 75
cyclists and 1,067 car or taxi occupants.

## Roundabout share, with and without a two-wheeler

A later reading joined each collision to the vehicle file and split collisions by whether any
vehicle had `vehicle_type` 1 "Pedal cycle", 2, 3, 4, 5 or 97 (motorcycles by engine size or
unknown) or 23 "Electric motorcycle". The outcome is `road_type` 1 "Roundabout"; the
comparison is all collisions with neither oil nor mud recorded.

| Collisions | Oil: at roundabout / all | Mud | Neither |
|---|---:|---:|---:|
| No two-wheeler | 19 / 334 (5.7%) | 11 / 896 (1.2%) | 18,757 / 349,735 (5.4%) |
| With a two-wheeler | 55 / 281 (19.6%) | 14 / 401 (3.5%) | 12,322 / 162,154 (7.6%) |

The reader computed odds ratios for being at a roundabout against collisions with neither,
Mantel–Haenszel over strata of urban or rural × speed limit, with Robins–Breslow–Greenland
95% intervals:
- Oil, no two-wheeler: 1.05 (0.66–1.68); crude 1.06 (0.67–1.69).
- Oil, with a two-wheeler: 2.59 (1.91–3.51); crude 2.96 (2.20–3.98).
- Mud: 0.25 (0.14–0.45) without a two-wheeler and 0.43 (0.25–0.73) with one.

## Wet surface in fine weather, by season

A later reading kept collisions in `weather_conditions` 1 "Fine no high winds" with
`road_surface_conditions` 1 "Dry" or 2 "Wet or damp", which leaves 356 of the 360 oil
collisions. They were split by month and compared with mud (hazard 15) and with collisions
carrying neither hazard. Summer is May–August, winter November–February, and the other four
months are counted together.

| Season | Oil: wet of all | Mud: wet of all | Neither: wet of all |
|---|---:|---:|---:|
| May–Aug | 31 of 128 (24.2%) | 38 of 126 (30.2%) | 6,829 of 155,156 (4.4%) |
| Mar–Apr, Sep–Oct | 54 of 126 (42.9%) | — | 13,410 of 137,953 (9.7%) |
| Nov–Feb | 68 of 102 (66.7%) | 285 of 390 (73.1%) | 31,439 of 112,223 (28.0%) |
| All | 153 of 356 (43.0%) | — | 51,678 of 405,332 (12.7%) |

In daylight (`light_conditions` 1), oil collisions were wet at 30 of 117 in summer and 51 of
74 in winter, against 3.9% and 24.0% for neither. The excess over the background, taken as
(p − p₀)/(1 − p₀), is 0.23 (about 0.14–0.31 from the oil proportion's normal interval alone)
in summer and 0.59 (0.45–0.73) in winter. For mud it is 0.26 and 0.64. In the dark there were
only 11 summer oil collisions.

A Mantel–Haenszel odds ratio for a wet surface, oil against neither, stratified by the three
month groups, daylight or not, urban or rural, speed limit and year, is 5.51 (4.34–7.00). By
season it is 6.21 (4.11–9.38) in summer and 4.41 (2.92–6.64) in winter; by light 6.80
(5.21–8.87) in daylight and 2.62 (1.51–4.56) otherwise. For mud the overall figure is 5.45
(4.62–6.43).

## Defects noticed

- **The seasonal split excludes other surface codes.** Four fine-weather oil collisions with
  a surface other than dry or wet (frost, snow, flood or missing) are left out of it, so its
  totals are 356 and 405,332 rather than 360 and 413,632, and "neither" excludes mud.
- **The coding changed in 2024.** Records for 2021–2023 were converted from "Oil or diesel"
  under special conditions at site; from 2024 most were collected under the new field. Unlike
  the defective-surface code, the yearly count did not jump when the field changed.
- **A conversion-sheet slip.** The conversion sheet also lists a `weather_conditions` code 6
  "Oil or diesel" mapped to hazard 14. The weather code list has 6 "Snowing + high winds", so
  that row likely belongs to `road_surface_conditions`. It does not affect these counts, which
  read hazard 14 only.
- **It is the officer's judgement.** Nothing defines how much oil must be present, or whether
  it contributed; it is recorded as present at the site.
- **Wet may be the spill.** An officer may record a surface wet or damp because of the spill
  itself. The files cannot tell rain-wet from fuel-wet.
- **Falls are undercounted.** A rider who falls alone and is not attended by police is likely
  missing.
- **Code 23 is shared.** In the casualty code list, 23 is both "Electric motorcycle rider or
  passenger" and "Personal Powered Transporter"; it is counted here with motorcycles, as in the
  defective-surface entry.
- **No exposure.** Nothing counts spills, their length, or traffic over them. These are shares,
  not risks.
