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

## TRA0305d, cars and taxis by hour of day

A later reading took sheet `TRA0305d` ("TRA0305d: Monthly average hourly traffic flows
(compared to 2019) for cars and taxis in Great Britain, annual from 2020"), rows 2020 to 2025,
"Cars and taxis", with 24 columns from "Hour of day: 00:00 to 01:00" to "Hour of day: 23:00 to
24:00". Units "Index number". Note 9: "Indices show average hourly flows for each month in
the year noted relative to the average hourly flow in the equivalent month in 2019." The base
is one value per month, so within a month the ratio of two hours' indices is the ratio of
their flows. As a check, the 24 values average 99.6 in August 2025 and 100.5 in September
2025. Rows for 2020–2022 carry note 5 (pandemic). No road type is given, so these are all
roads, and all days of the week.

The reader's within-month ratios, mean of 2022–2025 with the range over years:

| Ratio | June | July | August | September | October |
|---|---:|---:|---:|---:|---:|
| 15:00 / 17:00 | 0.933 | 0.919 (0.913–0.926) | 0.899 (0.880–0.921) | 0.914 (0.903–0.921) | 0.920 |
| 08:00 / 17:00 | 0.806 | 0.760 | 0.674 (0.669–0.684) | 0.804 (0.791–0.819) | 0.786 |
| 16:00 / 17:00 | 1.001 | 0.994 | 0.984 | 0.991 | 1.002 |
| 08:00 / 12:00 | 0.972 | 0.899 | 0.770 | 0.996 | 0.964 |
| 15:00 / 12:00 | 1.125 | 1.086 | 1.027 | 1.132 | 1.128 |
| 17:00 / 12:00 | 1.207 | 1.182 | 1.143 | 1.239 | 1.226 |

In 2025 the busiest hour was 16:00 in January–June and October–December and 17:00 in
July–September; 15:00 exceeded 17:00 only in December (190.7 against 183.2). August 2025:
15:00 173.8, 17:00 188.7, 08:00 126.7; September 2025: 182.0, 197.9 and 162.0.

The busiest hour's share of the 24-hour sum, 2022–2025 mean: January 0.0851, February
0.0837, March 0.0833, April 0.0816, May 0.0810, June 0.0809, July 0.0802, August 0.0807
(0.0789–0.0818), September 0.0825, October 0.0831, November 0.0831, December 0.0794.

The reader combined the two sheets for motorways: the busiest average hour of a month is
taken as the month's daily index from `TRA0305` times that month's busiest-hour share from
`TRA0305d`. This borrows the all-roads hourly shape, since no motorway hourly shape is given.
Motorway cars and taxis, August against September: 115 / 106.5 = 1.080 by day; times the
share ratio, 1.052 with 2022 shares, 1.077 with 2023, 1.058 with 2024, 1.039 with 2025, and
1.056 with the four-year mean. August against June, 1.048–1.080; July against September,
0.977–1.012. On all roads by the same method, August is 0.977 of September.

## Defects noticed

- **Indices only.** No vehicle-kilometres are given here, so the table shows the shape of the
  year for each vehicle type and road, not how much motorcycle traffic there is against car
  traffic.
- **Each row is relative to its own average.** A rural index cannot be compared with an urban
  one in absolute terms.
- **Counter coverage.** The table does not say how many counters, or where; motorcycles are a
  small share of counted traffic and may be classified less reliably.
- **Pandemic years.** The 5-year window includes 2021, flagged by note 5.
- **TRA0305d has no road type or day type.** Its hourly shape is for all roads and all days,
  so a weekday or motorway profile cannot be read from it.
