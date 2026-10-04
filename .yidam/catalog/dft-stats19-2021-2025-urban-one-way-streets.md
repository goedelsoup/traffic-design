---
name: "Department for Transport — road safety open data (STATS19), collision and casualty files 2021–2025, urban one-way streets against urban single carriageways"
description: "Police-recorded personal injury collisions on urban roads in Great Britain, 2021–2025, coded as on a one-way street or a single carriageway: severity, speed limit, police force (London or not), junction detail, casualties by type and severity, and pedestrian casualties by location, movement and speed limit."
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
[pedestrian location](dft-stats19-2021-2025-pedestrian-location.md) and
[bus-lane collisions](dft-stats19-2021-2025-bus-lane-collisions.md).

**What was read:** every collision row's `road_type`, `urban_or_rural_area`,
`collision_severity`, `speed_limit`, `police_force`, `junction_detail` and `collision_year`;
every casualty row's `casualty_type`, `casualty_class`, `casualty_severity`,
`pedestrian_location` and `pedestrian_movement`. Counts are by this catalog's own tally.

## Codes, from the data guide

- `road_type` 2 "One way street", 6 "Single carriageway". `urban_or_rural_area` 1 "Urban".
- `police_force` 1 "Metropolitan Police", 48 "City of London"; together they are counted
  here as London.
- `casualty_type` 0 "Pedestrian", 1 "Cyclist", 9 "Car occupant".
- `pedestrian_location` 5 "In carriageway, crossing elsewhere", 6 "On footway or verge", 9 "In
  carriageway, not crossing".
- `pedestrian_movement` 1 "Crossing from driver's nearside", 3 "Crossing from driver's
  offside", 7 "Walking along in carriageway, facing traffic".

## Counts, urban roads, 2021–2025

| | One-way street | Single carriageway |
|---|---:|---:|
| Collisions | 11,165 | 252,685 |
| Fatal / serious / slight | 40 / 1,917 / 9,208 | 2,069 / 56,184 / 194,432 |
| 20 mph limit | 6,491 | 60,052 |
| 30 mph limit | 4,553 | 181,503 |
| London police forces | 7,585 | 65,417 |
| Not at or within 20 m of a junction | 3,407 | 94,325 |
| Casualties | 12,551 | 301,364 |
| Killed / serious | 40 / 2,015 | 2,125 / 59,406 |
| Pedestrians | 3,937 | 66,407 |
| Cyclists | 2,673 | 48,388 |
| Car occupants | 3,092 | 125,250 |

By year, 2021 to 2025, one-way street collisions numbered 2,245, 2,313, 2,164, 2,133 and
2,310.

**Pedestrian casualties.**

| | One-way street | Single carriageway |
|---|---:|---:|
| All / killed / serious | 3,937 / 29 / 961 | 66,407 / 947 / 19,069 |
| At 20 mph: all / killed | 2,296 / 11 | 17,072 / 171 |
| At 30 mph: all / killed | 1,624 / 18 | 48,168 / 720 |
| In carriageway, crossing elsewhere | 1,284 | 26,248 |
| On footway or verge | 497 | 8,337 |
| In carriageway, not crossing | 562 | 5,758 |
| Crossing from driver's nearside | 1,163 | 21,694 |
| Crossing from driver's offside | 745 | 13,912 |
| Walking along in carriageway, facing traffic | 235 | 1,584 |

Cyclist casualties killed / serious: one-way street 5 / 520, single carriageway 162 / 11,108.

## Pedestrian severity, stratified

A later reading added `police_force`, `junction_detail`,
`did_police_officer_attend_scene_of_accident`, `light_conditions`, `age_of_casualty`,
`casualty_injury_based` and `casualty_adjusted_severity_serious`. The reader's
Mantel–Haenszel odds ratios, one-way street against single carriageway, urban pedestrian
casualties (3,937 against 66,407), with Robins–Breslow–Greenland intervals. "London" is
police forces 1 and 48; "junction" is `junction_detail` 0 against all others; "attended"
is code 1 against all others; age bands are under 16, 16–64, 65 and over and unknown.

| Strata | Killed | Killed or seriously injured |
|---|---|---|
| None (crude) | 0.51 (0.35–0.74) | 0.78 (0.72–0.84) |
| Speed limit | 0.60 (0.42–0.88) | 0.81 (0.75–0.87) |
| Limit × London × junction × attended | 0.66 (0.45–0.96) | 0.84 (0.78–0.91) |
| Limit × force × junction × attended × age band × daylight | 0.61 (0.41–0.89) | 0.84 (0.78–0.91) |
| Limit × injury-based reporting × London × junction × attended | — | 0.86 (0.80–0.93) |
| London only: limit × junction × attended | 0.65 (0.37–1.16) | 0.95 (0.86–1.06) |
| Outside London: limit × junction × attended | 0.66 (0.40–1.09) | 0.74 (0.66–0.82) |

Adjusted-severity shares (killed plus the summed adjusted probability of serious): London
25.5% on one-way streets against 27.4%; outside London 27.8% against 32.4%.

## Defects noticed

- **No exposure.** No length of one-way street and no traffic on it. These compare crash
  mixes, not risks.
- **London dominates.** Two thirds of the one-way street collisions were in the two London
  police forces, against a quarter of the single-carriageway ones. Differences may be London's,
  not the street's.
- **The road type is police-coded.** It names the road at the collision point; a two-way
  street with a one-way section, or a one-way slip, may be coded either way. The 2024 code 12
  "One way street/Slip road" does not occur in these files.
- **Contraflow is not recorded.** Whether a vehicle or a cyclist was travelling against the
  one-way flow cannot be read from these fields.
- **Severity recording changed.** Forces using injury-based reporting record more injuries as
  serious, and which forces do so was not read here. Comparisons here lean on fatal counts.
