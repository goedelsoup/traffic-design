---
name: "Police Service of Northern Ireland — police recorded injury road traffic collision statistics, 2021–2025, by speed limit, set against STATS19 for Great Britain"
description: "Record-level PSNI collision, vehicle and casualty files for Northern Ireland, 2021–2025, with their data guides, tallied by speed limit and casualty class; the same tallies of the DfT STATS19 files for Great Britain, 2021–2025, for comparison."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://admin.opendatani.gov.uk/dataset/police-recorded-injury-road-traffic-collision-statistics-northern-ireland-2025
    description: OpenDataNI dataset page for 2025 (Collision2025.csv, Vehicle2025.csv, Casualty2025.csv, Data Guide 2025); the 2021–2024 datasets follow the same naming with the year changed
  - kind: url
    value: https://admin.opendatani.gov.uk/dataset/e5ad2f7f-091b-4a9f-b563-e2291cadd464/resource/552668fe-54d4-4ba0-9ce5-fff9ca9725fa/download/data-guide_2025.pdf
    description: PSNI Data Guide 2025, 13 pages, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: STATS19 collision file, last 5 years, as read for the Great Britain comparison
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-last-5-years.csv
    description: STATS19 casualty file, last 5 years, as read for the Great Britain comparison
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page for STATS19
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: STATS19 open dataset data guide 2025 (code lists), as read
---

Police Service of Northern Ireland, *Police Recorded Injury Road Traffic Collision
Statistics Northern Ireland*, one dataset per year on OpenDataNI under the UK Open Government
Licence. The 2021 to 2025 datasets were read: three CSV files and a data guide each. For
Great Britain, the DfT STATS19 files are the same release as
[urban one-way streets](dft-stats19-2021-2025-urban-one-way-streets.md).

## What the sources say

- **Two separate systems.** The STATS19 files "provide detailed data for road collisions in
  Great Britain from 1979". (gov.uk data set page, "About this data".) Northern Ireland's
  collisions are published by the PSNI in its own files.
- **Files.** "The data is supplied in three files (in CSV format)": collisions, vehicles and
  casualties. (Data Guide 2025, p.2.)
- **Less detail for slight collisions.** "The Collision Report Form (CRF) changed on 1 April
  2010. The following variables are recorded for fatal and serious injury collisions only".
  The list includes junction detail, junction control, both pedestrian crossing variables,
  light, weather, road surface, pedestrian location and pedestrian movement. (Data Guide
  2025, p.12; the 2021 guide has the same text.)
- **Codes used here.** `a_type` 1 "Fatal injury collision", 2 "Serious injury collision", 3
  "Slight injury collision". `c_class` 5 "Pedestrian". `c_sever` 1 "Fatal". `a_speed` "Speed
  Limit". (Data Guide 2025, pp.3, 7.) In STATS19, `casualty_class` 3 is "Pedestrian" and
  `casualty_severity` 1 is "Fatal". (STATS19 data guide 2025, code list sheet.)

## Counts, 2021–2025, by this catalog's own tally

**Northern Ireland.** 24,646 collisions: 280 fatal, 3,803 serious, 20,563 slight. By year
4,704, 5,116, 5,058, 4,753 and 5,015. 38,396 casualties, 301 killed. 2,904 pedestrian
casualties, 68 killed.

The guide's rule holds in the files. Junction detail, light conditions and pedestrian
crossing facilities are filled for all 280 fatal and 3,803 serious collisions and for none of
the 20,563 slight ones. Pedestrian location is filled for 2,191 of 33,491 slight casualties,
all of them in fatal or serious collisions.

**Great Britain (STATS19).** 513,801 collisions, 7,553 fatal. 652,821 casualties, 8,033
killed. 94,398 pedestrian casualties, 1,924 killed.

| Speed limit (mph) | NI collisions | NI fatal | NI ped. casualties | NI ped. killed | GB collisions | GB fatal | GB ped. casualties | GB ped. killed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 164 | 1 | 77 | 1 | 88,096 | 410 | 24,106 | 222 |
| 30 | 12,294 | 62 | 2,426 | 34 | 267,325 | 2,325 | 63,478 | 973 |
| 40 | 1,934 | 21 | 124 | 5 | 44,750 | 804 | 3,670 | 214 |
| 50 | 904 | 3 | 30 | 0 | 22,666 | 654 | 763 | 95 |
| 60 | 8,382 | 182 | 233 | 27 | 62,703 | 2,409 | 1,791 | 190 |
| 70 | 963 | 11 | 13 | 1 | 28,258 | 951 | 589 | 230 |

NI also has 5 collisions coded at 5, 10, 15 or 25 mph; one of the 2,904 pedestrian
casualties is among them. GB has 3 collisions with the speed limit coded -1.

Killed, all road users: NI 200 at 60 mph and 63 at 30 mph; GB 2,629 and 2,392.

## Defects noticed

- **No exposure.** Neither source gives traffic or road length by speed limit, so these are
  crash mixes, not risks.
- **Severity is not comparable between the two.** The guides were not compared on how a
  serious injury is defined. Within GB, forces using injury-based reporting record more
  injuries as serious; which forces do so was not read here. Comparisons here lean on fatal
  counts.
- **Slight collisions lack detail in Northern Ireland.** Where a crossing was, the light,
  the weather and the pedestrian's movement are known only for fatal and serious collisions.
  Studies built on all-severity GB fields cannot be repeated there.
- **No urban or rural field.** The NI files have no urban/rural code, so the speed limit is
  the only proxy for road setting.
- **Small numbers.** NI has 68 pedestrian deaths in five years.
