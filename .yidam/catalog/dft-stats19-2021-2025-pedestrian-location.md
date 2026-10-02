---
name: "Department for Transport — road safety open data (STATS19), collision, vehicle and casualty files 2021–2025, pedestrian casualties by pedestrian location"
description: "Police-recorded personal injury collisions on public roads in Great Britain, 2021–2025; pedestrian casualties counted by where the pedestrian was (on a crossing facility, within 50 m of one, crossing elsewhere, on the footway), with fatal shares by speed limit and junction detail."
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
    description: open dataset data guide 2025 (code lists and conversion sheet), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
for the last 5 years: the same release and join as
[pedestrians by vehicle type](dft-stats19-2021-2025-pedestrians-by-vehicle-type.md), grouped
here by the casualty's `pedestrian_location`.

## What was read

Every row of the three files; the 2024 code list and the 2011-to-2024 conversion sheet of the
2025 data guide.

- **Codes, data guide.** `pedestrian_location` 1 = "Crossing on pedestrian crossing
  facility"; 4 = "Crossing elsewhere within 50m. of pedestrian crossing"; 5 = "In
  carriageway, crossing elsewhere"; 6 = "On footway or verge"; 9 = "In carriageway, not
  crossing"; 10 = "Unknown or other". `junction_detail` 0 = "Not at junction or within 20
  metres". `vehicle_manoeuvre` 19 = "Going ahead". `speed_limit`: "20,30,40,50,60,70 are the
  only valid speed limits on public highways".
- **Counts by the reader, all 94,398 pedestrian casualties 2021–2025.**

  | pedestrian location | casualties | share | fatal | fatal share |
  |---|---:|---:|---:|---:|
  | 1 on crossing facility | 15,540 | 16.5% | 225 | 1.45% |
  | 4 elsewhere within 50 m of crossing | 5,473 | 5.8% | 122 | 2.23% |
  | 5 crossing elsewhere | 34,401 | 36.4% | 630 | 1.83% |
  | 6 footway or verge | 12,235 | 13.0% | 193 | 1.58% |
  | 9 in carriageway, not crossing | 9,708 | 10.3% | 323 | 3.33% |
  | 10 unknown or other | 9,190 | 9.7% | 191 | 2.08% |

  Codes 2, 3, 7, 8 and −1 hold the remaining 7,851.
- **Code 5 by speed limit, casualties (fatal, fatal share).** 20 mph 8,203 (66, 0.80%);
  30 mph 24,358 (352, 1.45%); 40 mph 1,136 (71, 6.25%); 50 mph 205 (32, 15.61%); 60 mph 365
  (60, 16.44%); 70 mph 134 (49, 36.57%).
- **Code 1 by speed limit.** 20 mph 4,413 (35, 0.79%); 30 mph 10,124 (143, 1.41%); 40 mph 871
  (44, 5.05%).
- **Code 4 by speed limit.** 20 mph 1,560 (24, 1.54%); 30 mph 3,690 (80, 2.17%); 40 mph 191
  (14, 7.33%).
- **Code 5, other splits.** Urban 30,759. Struck by a vehicle going ahead 19,652. Junction
  detail known for 33,869, of which 16,098 (47.5%) were coded not at or within 20 m of a
  junction; by year 49.6%, 48.6%, 47.7%, 45.9% and 46.1%, 2021 to 2025.

## Defects noticed

- **Roundabouts were folded into "not at junction".** The conversion sheet maps the historic
  `junction_detail` codes 1 "Roundabout", 2 "Mini-roundabout" and 5 "Slip road" to the new
  code 0 "Not at or within 20 metres of junction". So for years converted from the old
  specification, code 0 includes roundabouts and slip roads. The small fall in the code-0
  share after 2023 fits that, but the files do not say which years were converted.
- **Location is the police officer's coding.** Whether a casualty "crossing elsewhere" was
  crossing midblock or across a junction arm is given only by the junction field, with the
  defect above.
- **No exposure.** The files hold no count of crossings by location, so a share of casualties
  is not a risk per crossing.
- **Speed limit is not impact speed.** It is the posted limit at the collision site.
