---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, pedestrian casualties in Scotland and England by where the pedestrian was, before and after 2024"
description: "Police-recorded pedestrian casualties in Scotland (Police Scotland) and England, split into 2021–2023 and 2024–2025, by the pedestrian's recorded location and whether they were masked by a parked or stationary vehicle; a local tally."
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
---

Department for Transport, *Road safety open data*, the collision and casualty files for the
last 5 years; the same release as
[midblock crossings by pedestrian location](dft-stats19-2021-2025-midblock-crossing-pedestrian-location.md).

**What was read:** every collision row's `police_force` and every pedestrian casualty row's
`collision_year`, later `date`, `pedestrian_location` and `pedestrian_movement`. Pedestrians are casualty
class 3. Counts are by this catalog's own tally.

Code labels, from the data guide, sheet 1:
- `police_force` 99 "Police Scotland", "category introduced in 2019". It is the only Scottish
  code in these files. England here is every force other than 99 and the Welsh forces 60–63
  ("North Wales", "Gwent", "South Wales", "Dyfed-Powys").
- `pedestrian_location` 6 "On footway or verge"; 9 "In carriageway, not crossing"; 10
  "Unknown or other".
- `pedestrian_movement` 2 and 4, crossing from nearside or offside "masked by parked or
  stationary vehicle".

## Pedestrian casualties by location

| | Scotland 2021–23 | Scotland 2024–25 | England 2021–23 | England 2024–25 |
|---|---:|---:|---:|---:|
| Pedestrian casualties | 2,625 | 1,765 | 50,972 | 36,466 |
| On footway or verge (6) | 284 (10.8%) | 188 (10.7%) | 6,515 (12.8%) | 4,944 (13.6%) |
| In carriageway, not crossing (9) | 261 (9.9%) | 160 (9.1%) | 5,296 (10.4%) | 3,564 (9.8%) |
| Masked by parked or stationary vehicle (2, 4) | 340 (13.0%) | 212 (12.0%) | 4,002 (7.9%) | 2,525 (6.9%) |
| Unknown or other (10) | 124 (4.7%) | 149 (8.4%) | 5,320 (10.4%) | 3,423 (9.4%) |

Scotland by year, location 9: 82, 100, 79, 83, 77; location 10: 39, 31, 54, 57, 92.

## Scotland against England, before and after

A later reading (2026-10-03) set aside casualties with location 10, −1 or 99 and compared
shares among the rest; the reader's odds ratios, after against before, Woolf intervals, and
the ratio of the two (Scotland over England):

| Location | Scotland after / before | England after / before | Ratio |
|---|---|---|---|
| In carriageway, not crossing (9) | 160 / 1,615 against 261 / 2,501; 0.94 (0.77–1.16) | 3,564 / 32,998 against 5,296 / 45,647; 0.92 (0.88–0.97) | 1.02 (0.83–1.27) |
| On footway or verge (6) | 188 against 284; 1.03 (0.85–1.25) | 4,944 against 6,515; 1.06 (1.02–1.10) | 0.97 (0.80–1.19) |
| Masked (movement 2, 4) | 205 against 335; 0.94 (0.78–1.13) | 2,474 against 3,912; 0.86 (0.82–0.91) | 1.09 (0.90–1.32) |

Moving 11–31 December 2023 out of the before period (by `date`) gives 1.00 (0.81–1.24),
0.98 (0.80–1.20) and 1.08 (0.89–1.31). As counts, location 9 averaged 87 a year in Scotland
before and 80 after, against 1,765 and 1,782 in England: a ratio of rates of 0.91, with a
Poisson interval of about 0.75–1.11 by the reader.

## Defects

- **No exposure.** Nothing counts walking or parked vehicles. These are shares of casualties.
  [verified]
- **Parking is not recorded.** No field says whether a vehicle was parked on the footway.
  [verified]
- **Small counts.** Scotland has fewer than 100 pedestrians a year in carriageway location 9.
  [verified]
- **A cut at the year.** 2021–2023 includes the last three weeks of 2023 after the Scottish
  prohibition began on 11 December 2023. [inference]
- **Rising unknowns.** Scotland's "Unknown or other" rose to 92 in 2025. [verified]
