---
name: "Department for Transport — Road traffic estimates table TRA0305, average daily traffic flow by month (Great Britain, 5-year average to 2025)"
description: "Road traffic estimates table TRA0305 for Great Britain, last updated May 2026: indices of average daily traffic in each month relative to the 5-year average, by vehicle type and road type, from DfT automatic traffic counters; the 2021 to 2025 rows read from the gov.uk ODS file."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a0b7d77c75cc34a8ff8f485/tra0305-traffic-distribution-by-month.ods
    description: TRA0305 ODS workbook, as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-traffic-estimates-tra
    description: gov.uk statistical data set page, "Road traffic estimates (TRA)"
---

Department for Transport, *Road traffic estimates*, table TRA0305 ("Average daily traffic flow
by month in Great Britain, 5-year average, annual from 2006"). Official statistics; the cover
sheet states "Last updated: May 2026" and gives the data source as "Department for Transport
National Road Traffic Survey"; the table of contents gives "Department for Transport Automatic
Traffic Counters". A companion to
[TRA0307 and TRA0308](dft-tra0307-tra0308-traffic-by-hour-and-day.md).

## What was read

The cover, contents and notes sheets, and the "2021 to 2025" rows of sheet `TRA0305`
("Average daily traffic flows by month in Great Britain, 5-year average, annual from 2016"),
converted from ODS by the reader.

- **Units.** "Index number". "Values in this table will not sum as they are indices." Note 7:
  "Indices show average daily flow in each month relative to the average daily flow over the
  whole 5-year period for that combination of vehicle type and road."
- **Road types.** "All road", "Motorway", "Rural road", "Urban road". Note 6: "Urban roads are
  roads within an urban area - with a population of 10,000 or more in England and Wales, and
  with a population of 3,000 or more in Scotland. All other roads are classified as rural."
- **Other notes on these rows.** Note 3, "Figures affected by Easter" (March, April); note 4,
  "Figures affected by Christmas" (December); note 5, "These figures are affected by the
  coronavirus (COVID-19) pandemic. Take caution when interpreting these data and comparing
  them with other time periods."; note 10, historic figures "are subject to revision".

## 2021 to 2025, motorcycles and cars and taxis

Columns "Other Vehicles: Motorcycles" and "Cars and Taxis", January to December.

| Road | Vehicle | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| All road | Motorcycles | 56.1 | 66.6 | 85.9 | 110.2 | 128 | 142.8 | 132.9 | 132.5 | 118.5 | 92.6 | 74.6 | 57.6 |
| All road | Cars and taxis | 85.4 | 92.4 | 97 | 100.4 | 103.7 | 105.9 | 104.9 | 104.7 | 104.9 | 103.2 | 101.4 | 95.6 |
| Rural road | Motorcycles | 41.8 | 54.2 | 79.6 | 115.1 | 140.6 | 158 | 143.1 | 148.2 | 125.1 | 86.8 | 62 | 43.1 |
| Rural road | Cars and taxis | 84.4 | 91.3 | 96.8 | 100.8 | 104.3 | 106.6 | 105.6 | 106 | 105.2 | 103.2 | 100.9 | 94.4 |
| Urban road | Motorcycles | 67 | 75.8 | 91 | 107.6 | 118.2 | 130.2 | 125.1 | 120.9 | 113.1 | 97.1 | 84.2 | 68.6 |
| Urban road | Cars and taxis | 90 | 95.6 | 100.1 | 100.2 | 103.3 | 104.4 | 101.7 | 97.7 | 103.7 | 102.6 | 103.4 | 97.1 |
| Motorway | Motorcycles | 44.4 | 57.7 | 77.1 | 103.8 | 141.4 | 165.3 | 143.4 | 141.5 | 128.5 | 87.1 | 62.9 | 44.8 |

For all motor vehicles on all roads the same rows run from 86 in January to 106.1 in June.

## 2021 to 2025, other vehicle types, June to September

Columns "Cars and Taxis", "Light Commercial Vehicles", "Heavy Goods Vehicles", "Other
Vehicles: Buses and Coaches" and "All Motor Vehicles", for June, July, August and September,
read in a second pass.

| Road | Month | Cars and taxis | LCV | HGV | Buses and coaches | All motor vehicles |
|---|---|---:|---:|---:|---:|---:|
| All road | Jun | 105.9 | 105 | 105 | 106.9 | 106.1 |
| All road | Jul | 104.9 | 103.4 | 103.9 | 103.4 | 104.9 |
| All road | Aug | 104.7 | 100.9 | 100.2 | 95.6 | 103.9 |
| All road | Sep | 104.9 | 105.2 | 104.7 | 105.3 | 105.1 |
| Motorway | Jun | 107.4 | 105.7 | 104.4 | 111.6 | 106.8 |
| Motorway | Jul | 109.5 | 106.4 | 103.9 | 111.5 | 108.3 |
| Motorway | Aug | 115 | 107.1 | 100 | 104.1 | 111.8 |
| Motorway | Sep | 106.5 | 106.8 | 104.6 | 106.3 | 106.4 |
| Rural road | Jun | 106.6 | 105 | 105.7 | 110.3 | 106.6 |
| Rural road | Jul | 105.6 | 103.8 | 104.5 | 105.3 | 105.5 |
| Rural road | Aug | 106 | 102.2 | 101.1 | 92.1 | 105.3 |
| Rural road | Sep | 105.2 | 105.4 | 105 | 107.4 | 105.4 |
| Urban road | Jun | 104.4 | 104.4 | 105.4 | 104.3 | 104.8 |
| Urban road | Jul | 101.7 | 100.6 | 102.5 | 101.4 | 101.9 |
| Urban road | Aug | 97.7 | 94.1 | 97.5 | 96.5 | 97.5 |
| Urban road | Sep | 103.7 | 103.7 | 103.6 | 103.9 | 103.8 |

Motorway cars and taxis in the remaining months: Jan 79.1, Feb 88.6, Mar 91.5, Apr 99.9, May
103.3, Oct 104, Nov 98.7, Dec 95.8. Urban all motor vehicles: Jan 90.1, Feb 95.7, Mar 100.4,
Apr 100.2, May 103.3, Oct 102.8, Nov 103.5, Dec 96.

## Defects noticed

- **Indices only.** No vehicle-kilometres are given here, so the table shows the shape of the
  year for each vehicle type and road, not how much motorcycle traffic there is against car
  traffic.
- **Each row is relative to its own average.** A rural index cannot be compared with an urban
  one in absolute terms.
- **Counter coverage.** The table does not say how many counters, or where; motorcycles are a
  small share of counted traffic and may be classified less reliably.
- **Pandemic years.** The 5-year window includes 2021, flagged by note 5.
