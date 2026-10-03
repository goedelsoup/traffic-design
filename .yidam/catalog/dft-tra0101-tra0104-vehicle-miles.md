---
name: "Department for Transport — Road traffic estimates, tables TRA0101 and TRA0104 (vehicle miles by vehicle type and road class)"
description: "Annual vehicle miles driven in Great Britain by vehicle type, and by vehicle type and road class with an urban–rural split, from the National Road Traffic Survey; read for 2021–2025, for cars and taxis and for light commercial vehicles, later for buses and coaches and for motorcycles."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-traffic-estimates-tra
    description: gov.uk statistical data set page, "Road traffic estimates (TRA)"
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a0b7b9ec75cc34a8ff8f481/tra0101-miles-by-vehicle-type.ods
    description: TRA0101, as read
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a0b7be9f7c2e79c33db9143/tra0104-miles-by-vehicle-and-road-type.ods
    description: TRA0104, as read
---

Department for Transport, *Road traffic estimates (TRA)*, tables TRA0101 "Road traffic
(vehicle miles) by vehicle type in Great Britain, annual from 1949" and TRA0104 "Road traffic
(vehicle miles) by vehicle type and road class in Great Britain, annual from 1993". The page
was first published 5 July 2018 and last updated 30 September 2026; the TRA0101 cover sheet
reads "Last updated: May 2026". Titles and dates are from the gov.uk content API and the
cover sheets.

## What was read

The cover sheet, notes and data sheet of each table; the 2021–2025 columns closely.

- **Source, cover sheet.** "Department for Transport National Road Traffic Survey". The
  statistics are labelled "accredited official statistics".
- **Definition, note 1.** "Light Commercial Vehicles do not exceed 3,500 kilograms gross
  vehicle weight, post 1982."
- **Urban, TRA0104 note 7.** "Urban roads are roads within an urban area - with a population
  of 10,000 or more in England and Wales, and with a population of 3,000 or more in
  Scotland. All other roads are classified as rural."
- **TRA0101, billion vehicle miles.**

  | year | Cars and Taxis | Light Commercial Vehicles |
  |---|---:|---:|
  | 2021 | 221.4 | 54.4 |
  | 2022 | 244 | 57.5 |
  | 2023 | 251.3 | 57.8 |
  | 2024 | 256.1 | 58.5 |
  | 2025 | 262.4 | 58.8 |

  Summed by the reader, 2021–2025: cars and taxis 1,235.2, light commercial vehicles 287.0.
- **TRA0104, urban roads, billion vehicle miles, 2021–2025.** 'A' road trunk urban: cars and
  taxis 3, 3.3, 3.4, 3.5, 3.6; light commercial 0.7, 0.8, 0.8, 0.8, 0.8. 'A' road principal
  urban: cars and taxis 31, 33.3, 34.2, 34.9, 35.4; light commercial 5.8, 6.2, 6.3, 6.3, 6.3.
  Minor road urban: cars and taxis 49.3, 53.1, 54.3, 55.3, 55.7; light commercial 10.1, 9.9,
  9.8, 10, 9.9. Summed by the reader: cars and taxis 453.3, light commercial 84.5.
  Motorways are not split by urban and rural.

- **Buses and coaches, and motorcycles (read 2026-10-03).** TRA0101, billion vehicle miles,
  2021–2025: "Other Vehicles: Buses and Coaches" 1.8, 2.0, 1.9, 2.0, 2.0; "Other Vehicles:
  Motorcycles" 2.5, 2.8, 2.9, 3.0, 3.0. Summed by the reader: buses and coaches 9.7,
  motorcycles 14.2. Note 3: "Total of all other vehicles (such as motorcycles, buses, and
  coaches)." TRA0104, 2021–2025, buses and coaches: motorway 0.1, 0.1, 0.2, 0.2, 0.2; 'A'
  trunk rural 0.1 each year; 'A' principal rural 0.2, 0.3, 0.3, 0.3, 0.3; 'A' trunk urban
  0.0 each year; 'A' principal urban 0.4, 0.5, 0.5, 0.5, 0.5; minor rural 0.3 each year;
  minor urban 0.6, 0.7, 0.6, 0.6, 0.6. Motorcycles: motorway 0.1, 0.2, 0.2, 0.2, 0.2; 'A'
  trunk rural 0.2 each year; 'A' principal rural 0.4, 0.4, 0.4, 0.4, 0.5; 'A' trunk urban 0.0
  each year; 'A' principal urban 0.4, 0.5, 0.5, 0.5, 0.6; minor rural 0.4, 0.5, 0.4, 0.4,
  0.4; minor urban 1.0, 1.0, 1.1, 1.1, 1.1. Summed by the reader, urban: buses and coaches
  5.5, motorcycles 7.8; rural and motorway: buses and coaches 4.2, motorcycles 6.1.

## Defects noticed

- **Note 7 on 2020–2022.** "These figures are affected by the coronavirus (COVID-19)
  pandemic."
- **Cars and taxis are one column.** Taxi and private-hire mileage cannot be separated.
- **Small classes, coarse cells.** Bus and motorcycle cells are 0.0–1.1 billion at 0.1
  precision, so urban sums of ten cells can be off by up to 0.5 billion, about a tenth. The
  table does not say whether minibuses count as buses and coaches.
- **Rounding.** Values are given to 0.1 billion, and the sheet says "Values in this table may
  not sum due to rounding."
- **Urban is defined by population.** The definition in note 7 is not shown to be the one the
  police use when they code a collision as urban in STATS19, so dividing urban casualties by
  urban miles assumes the two match.
