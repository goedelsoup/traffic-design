---
name: "Department for Transport — road safety open data (STATS19), vehicle and casualty files, last 5 years (2021–2025)"
description: "Police-recorded personal injury collisions on public roads in Great Britain, 2021–2025, from the DfT road safety open data page (2025 final data added 30 July 2026); the vehicle and casualty files joined to count pedestrian casualties by the manoeuvre of the vehicle that struck them, decoded with the 2025 open dataset data guide."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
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

Department for Transport, *Road safety open data*, "Road Safety Data - Vehicles - last 5 years"
and "Road Safety Data - Casualties - last 5 years". The page was first published 25 September
2025; its change history reads "2025 final data added." on 30 July 2026, and it says "The
latest data are currently final figures for 2025". Title, dates and file names are from the
gov.uk content API for the page.

## What was read

The page text; the 2024 code list and the 2011-to-2024 conversion sheet of the 2025 data
guide; and every row of the two files. The files hold collision years 2021 to 2025.

- **Scope, page text.** "The statistics relate only to personal injury collisions on public
  roads that are reported to the police, and subsequently recorded, using the STATS19
  collision reporting system."
- **Join, data guide.** `vehicle_reference` is a "unique value for each vehicle in a singular
  accident. Can be used to join a Casualty to a vehicle".
- **Codes, data guide.** `casualty_class` 3 = "Pedestrian"; `vehicle_manoeuvre` 1 =
  "Reversing", with the historic code 1 "Reversing" mapped to it unchanged;
  `casualty_severity` 1 = "Fatal"; `age_band_of_casualty` 1 = "0 - 5" and 11 = "Over 75";
  `pedestrian_location` 6 = "On footway or verge"; `vehicle_type` 9 = "Car" and 19 = "Van /
  Goods 3.5 tonnes mgw or under".
- **Counts by the reader.** Each pedestrian casualty was joined to the vehicle row with the
  same `collision_index` and `vehicle_reference`; all 94,398 pedestrian casualties matched
  (16,654 in 2021, 19,327 in 2022, 19,263 in 2023, 19,176 in 2024 and 19,978 in 2025).

  | | vehicle reversing | any other or unknown manoeuvre |
  |---|---:|---:|
  | pedestrian casualties | 5,597 | 88,801 |
  | of which fatal | 85 | 1,839 |
  | aged 0–5 | 186 | 3,419 |
  | aged over 75 | 1,144 | 5,167 |
  | fatal, aged over 75 | 44 | 408 |
  | fatal, aged 0–5 | 2 | 25 |
  | on footway or verge | 1,305 | 10,930 |

  Of the 5,597 struck by a reversing vehicle, 4,220 were struck by a car and 890 by a van or
  goods vehicle of 3.5 tonnes or under. Going ahead (code 19) accounted for 52,150 pedestrian
  casualties; manoeuvre was "unknown (self reported)" for 5,489 and missing for 3,071.
  Among the 6,311 pedestrian casualties over 75, 2,461 were struck by a vehicle going ahead,
  1,144 by one reversing and 1,117 by one turning right.

## Defects noticed

- **Public roads only.** By the page's own scope statement, collisions on private driveways
  and in off-street car parks are outside the data. Those are places where reversing is
  common, so the reversing count is a floor, not an estimate of all back-over injuries.
- **No exposure.** The data hold no count of reversing manoeuvres or of people walking by
  age, so a share of casualties is not a risk per manoeuvre or per walker.
- **Manoeuvre unknown for 9%.** 8,560 of the 94,398 pedestrian casualties have the manoeuvre
  unknown or missing; how many of them were reversing cannot be told.
- **The join is the reader's reading.** The guide says `vehicle_reference` joins a casualty
  to a vehicle; that for a pedestrian this is the vehicle that struck them is the usual
  reading of STATS19, not a sentence quoted from the guide.
- **Severity recording changed.** The page says injury-based severity reporting "appears to
  have led to a change in the reported severity of road casualties". Only fatal and total
  counts are used above, which that change does not alter.

The counts can be reproduced by joining the two files on `collision_index` and
`vehicle_reference`, keeping `casualty_class` 3, and grouping by `vehicle_manoeuvre`.
