---
name: "Department for Transport — road safety open data (STATS19), collision and casualty files 2021–2025, pedestrian casualties in collisions within 50 m of a footbridge or subway"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, in collisions whose nearest pedestrian crossing facility within 50 m was a footbridge or subway: severity, the pedestrian's location and movement, road type and speed limit, against all pedestrian casualties."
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
    description: open dataset data guide 2025 (code lists and 2011-to-2024 conversion), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision and casualty files for the
last 5 years; the same release as
[pedestrian location](dft-stats19-2021-2025-pedestrian-location.md).

**What was read:** every collision row's `pedestrian_crossing`, `speed_limit`, `road_type`,
`first_road_class`, `urban_or_rural_area`, `light_conditions` and `collision_year`; every
casualty row's `casualty_class`, `casualty_severity`, `pedestrian_location`,
`pedestrian_movement` and `age_band_of_casualty`. Counts are by this catalog's own tally.

Code labels, from the data guide, sheet `2024_code_list`: `pedestrian_crossing` 16
"Footbridge or subway", 0 "No physical crossing facility within 50m"; the field was "New
field added with the 2024 data - data collected in or converted to the 2024 STATS19
specification". In sheet `2011_to_2024_conversion`,
`pedestrian_crossing_physical_facilities_historic` 7 "Footbridge or subway" converts to 16.
`casualty_class` 3 is a pedestrian. `pedestrian_location` 1 "Crossing on pedestrian crossing
facility", 4 "Crossing elsewhere within 50m. of pedestrian crossing", 5 "In carriageway,
crossing elsewhere", 6 "On footway or verge", 7 "On refuge, central island or central
reservation", 8 "In centre of carriageway - not on refuge, island or central reservation", 9
"In carriageway, not crossing", 10 "Unknown or other". `road_type` 3 "Dual carriageway".
`casualty_severity` 1 "Fatal", 2 "Serious", 3 "Slight".

**The set.** 1,200 collisions of all kinds had `pedestrian_crossing` 16. Pedestrian casualties
in them: 168, against 94,398 pedestrian casualties in all collisions. By year, 2021 to 2025:
29, 33, 29, 44 and 33.

| 2021–2025, pedestrian casualties | Footbridge or subway within 50 m | All |
|---|---:|---:|
| Casualties | 168 | 94,398 |
| Fatal / serious / slight | 14 / 48 / 106 | 1,924 / 27,168 / 65,306 |
| Dual carriageway | 62 | 8,363 |
| Speed limit 40, 50, 60 or 70 mph | 52 | 6,813 |
| Rural | 29 | 11,794 |
| Darkness (light conditions 4 to 7) | 65 | 27,093 |

By location, footbridge or subway set (all pedestrians): 1 crossing on the facility, 11
(15,540); 4 within 50 m of a crossing, 19 (5,473); 5 crossing elsewhere, 62 (34,401); 6 on
footway or verge, 28 (12,235); 7 on refuge or central reservation, 4 (616); 8 in centre of
carriageway, 22 (6,638); 9 in carriageway, not crossing, 8 (9,708); 10 unknown or other, 13
(9,190); 2 zig-zag approach, 1 (355).

By speed limit and road type, fatal / serious / slight:

| | Footbridge or subway: casualties | F / S / Sl | All: casualties | F / S / Sl |
|---|---:|---|---:|---|
| 40 mph or more, dual carriageway | 37 | 13 / 15 / 9 | 2,353 | 371 / 917 / 1,065 |
| 40 mph or more, other road types | 15 | 1 / 1 / 13 | 4,460 | 358 / 1,634 / 2,468 |
| 20 or 30 mph, dual carriageway | 25 | 0 / 10 / 15 | 6,010 | 123 / 1,944 / 3,943 |
| 20 or 30 mph, other road types | 91 | 0 / 22 / 69 | 81,575 | 1,072 / 22,673 / 57,830 |

## Defects noticed

- **"Within 50 m" is of the collision, not the pedestrian's route.** The field records the
  nearest facility to the collision. It does not say whether the pedestrian could have used
  the footbridge or subway, or was heading for it.
- **The code says nothing about which kind.** Footbridge and subway share one code; ramps,
  stairs and lifts are not recorded.
- **Small numbers.** 168 casualties and 14 deaths over five years. Casualties in one
  collision are not independent.
- **Location 1 is unclear here.** Eleven pedestrians are coded as on a crossing facility;
  whether that means the footbridge itself, or another crossing nearby, is not stated.
- **No exposure.** No count of pedestrians crossing at grade, or using the bridge or subway.
- **Converted field.** Years before 2024 were converted from the 2011 specification's
  physical-facilities field.
