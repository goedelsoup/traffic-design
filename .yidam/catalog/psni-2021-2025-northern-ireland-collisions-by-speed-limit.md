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

## Severity mix standardised by speed limit

A later reading (2026-10-03) took STATS19 `collision_severity` (1 "Fatal", 2 "Serious",
3 "Slight") and `collision_injury_based` (0 "Based on severity reporting", 1 "Based on Injury
code reporting") for every GB collision, by speed limit.

| GB, 2021–2025 | Fatal | Serious | Slight | Injury-based reporting |
|---|---:|---:|---:|---:|
| 20 mph | 410 | 16,904 | 70,782 | 32,395 |
| 30 mph | 2,325 | 58,222 | 206,778 | 169,944 |
| 40 mph | 804 | 10,691 | 33,255 | 29,654 |
| 50 mph | 654 | 5,771 | 16,241 | 14,114 |
| 60 mph | 2,409 | 19,219 | 41,075 | 42,292 |
| 70 mph | 951 | 6,005 | 21,302 | 20,648 |
| All | 7,553 | 116,813 | 389,435 | 309,049 |

Applying each GB limit's fatal, serious and slight shares to Northern Ireland's 24,641
collisions at 20–70 mph, by this catalog's arithmetic, gives 523 fatal, 6,175 serious and
17,943 slight. Northern Ireland recorded 280, 3,803 and 20,563 over all limits, so 0.54,
0.62 and 1.15 times the expected. By limit, the fatal ratio is 62 / 106.9 = 0.58 at 30 mph
and 182 / 322.0 = 0.57 at 60 mph. Fatal as a share of fatal and serious is 7.8% expected and
6.9% recorded.

### By GB reporting system

A further reading split the GB collisions by `collision_injury_based` before standardising.
GB collisions by year, severity-based (0) / injury-based (1): 2021 50,929 / 50,158; 2022
50,275 / 55,729; 2023 48,241 / 56,017; 2024 41,630 / 59,297; 2025 13,677 / 87,848.

| GB collisions | 30 mph: fatal / serious / slight | 60 mph: fatal / serious / slight |
|---|---|---|
| Severity-based (0) | 0.71% / 17.15% / 82.14% of 97,381 | 3.58% / 25.52% / 70.91% of 20,411 |
| Injury-based (1) | 0.96% / 24.43% / 74.61% of 169,944 | 3.97% / 33.13% / 62.90% of 42,292 |

Expected for Northern Ireland at each subset's shares by limit, by this catalog's arithmetic:

| Standard | Expected fatal / serious / slight | NI recorded over expected | Fatal share of fatal and serious |
|---|---|---|---|
| All GB | 523 / 6,175 / 17,943 | 0.54 / 0.62 / 1.15 | 7.8% |
| GB severity-based only | 483 / 5,021 / 19,137 | 0.58 / 0.76 / 1.07 | 8.8% |
| GB injury-based only | 545 / 6,792 / 17,304 | 0.51 / 0.56 / 1.19 | 7.4% |

Northern Ireland recorded 6.9%. Its own mix, fatal / serious / slight: 30 mph 62 / 1,549 /
10,683 (0.50% / 12.60% / 86.90%); 60 mph 182 / 1,755 / 6,445 (2.17% / 20.94% / 76.89%).
The two GB subsets are different forces and, by 2025, mostly
different years; which forces report which way was not read.

## Defects noticed

- **No exposure.** Neither source gives traffic or road length by speed limit, so these are
  crash mixes, not risks.
- **Severity is not comparable between the two.** The guides were not compared on how a
  serious injury is defined. Within GB, forces using injury-based reporting record more
  injuries as serious; which forces do so was not read here. 309,049 of 513,801 GB
  collisions were reported that way. Comparisons here lean on fatal
  counts.
- **Slight collisions lack detail in Northern Ireland.** Where a crossing was, the light,
  the weather and the pedestrian's movement are known only for fatal and serious collisions.
  Studies built on all-severity GB fields cannot be repeated there.
- **No urban or rural field.** The NI files have no urban/rural code, so the speed limit is
  the only proxy for road setting.
- **Small numbers.** NI has 68 pedestrian deaths in five years.
