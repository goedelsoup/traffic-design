---
name: "Department for Transport — Road traffic estimates tables TRA0307 and TRA0308 (Great Britain, to 2025)"
description: "Two road traffic estimates tables for Great Britain, last updated May 2026: hourly traffic indices by day of the week for all motor vehicles (TRA0307) and for cars and taxis, light commercial vehicles and heavy goods vehicles (TRA0308), from DfT automatic traffic counters; the 2019 and 2025 rows read from the gov.uk ODS files."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a0b7e78c510c3913d8267ce/tra0307-traffic-distribution-by-time-of-day.ods
    description: TRA0307 ODS workbook, as read
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a0b7ea0fcae986635db9142/tra0308-traffic-distribution-by-time-of-day-and-selected-vehicle-type.ods
    description: TRA0308 ODS workbook, as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-traffic-estimates-tra
    description: gov.uk statistical data set page, "Road traffic estimates (TRA)"
---

Department for Transport, *Road traffic estimates*, tables TRA0307 ("Traffic distribution by time
of day and day of the week on all roads in Great Britain, annual from 2008") and TRA0308 ("Traffic
distribution on all roads by time of day and day of the week, for selected vehicle types in Great
Britain, annual from 2008"). Official statistics; both workbooks state "Last updated: May 2026".
Titles and dates are from the workbooks' cover sheets and tables of contents; the source is given
as "Department for Transport Automatic Traffic Counters".

## What was read

The cover, contents and notes sheets of both workbooks, and the 2019 and 2025 rows of the main
sheets, converted from ODS by the reader.

- **Units.** "Index number", one value per clock hour and day of the week. "Values in this table
  will not sum as they are indices."
- **TRA0307, all motor vehicles, 2025.**
  - Saturday peaks at 12:00–13:00 (186.2), with 169.5, 183.6, 186.2, 177.4 and 166.3 from
    10:00 to 15:00. At 08:00–09:00 it is 100.9.
  - Sunday peaks at 12:00–13:00 (176.3).
  - Tuesday: 195.9 at 08:00–09:00, 209.8 at 16:00–17:00 and 207.0 at 17:00–18:00; 149.4 at
    12:00–13:00.
  - Friday: 208.1 at 15:00–16:00 and 209.6 at 16:00–17:00.
  - 00:00–01:00: Saturday 20.7, Sunday 24.0, Tuesday 11.4.
- **TRA0307, 2019.** Saturday 12:00–13:00 180.3; Tuesday 08:00–09:00 200.1 and 17:00–18:00
  210.1.
- **TRA0308, 2025, vehicle types.** Rows for "Cars and Taxis", "Light Commercial Vehicles" and
  "Heavy Goods Vehicles". Cars and taxis: Saturday 198.1 at 12:00–13:00, against Tuesday 143.2
  at 12:00–13:00 and 213.7 at 17:00–18:00. Heavy goods vehicles on Saturday: 78.6 at 08:00–09:00 and 75.3 at
  12:00–13:00, against 213.1 and 219.0 on Tuesday.
- **2021–2025 rows.** A later reading took all 168 hourly values for each year 2021–2025 from
  TRA0307 and from the TRA0308 "Cars and Taxis" rows, for the car-only comparison in
  [collisions per traffic by hour](dft-stats19-2021-2025-collisions-per-traffic-by-hour.md).
- **The week's 168 values together.** A later reading averaged all 168 hourly values of each
  year and series. TRA0307: 99.99 in 2019, 2024 and 2025. TRA0308 cars and taxis: 99.99,
  100.00 and 100.00; light commercial vehicles 99.97 in each; heavy goods vehicles 99.94,
  99.89 and 99.93. Day means of the 24 hours, cars and taxis 2025: Monday 99.5, Tuesday
  101.9, Wednesday 102.1, Thursday 104.1, Friday 109.2, Saturday 96.6, Sunday 86.7; heavy
  goods vehicles 2025: 116.5, 126.5, 124.7, 127.3, 118.5, 49.7 and 36.5.
- **The busiest weekday car hour, 2022–2025.** TRA0308 "Cars and Taxis": the highest of the
  120 Monday–Friday hourly values was 218.6 (Thursday 17:00–18:00) in 2022, 218.7 (Thursday
  17:00–18:00) in 2023, 217.7 (Friday 16:00–17:00) in 2024 and 213.8 (Thursday
  17:00–18:00) in 2025; mean 217.2. The 17:00–18:00 row, Monday to Friday, 2025: 200.4,
  213.7, 212.4, 213.8, 205.9. Saturday's highest in 2025 was 198.1 and Sunday's 189.6, both
  at 12:00–13:00. As shares of an average day (24 × 100), the reader's arithmetic: 217.2 is
  9.05%, Saturday's 198.1 is 8.25%.
- **Against the busiest average hour of August.** The reader multiplied a month's daily index
  from [TRA0305](dft-tra0305-traffic-by-month.md) by 24 and by that month's busiest-hour
  share from TRA0305d (August, 2022–2025 mean, 0.0807), putting it on the same "average hour
  = 100" scale: all roads, cars and taxis, 104.7 × 24 × 0.0807 = 202.8; motorways, 115 × 24
  × 0.0807 = 222.7. Against the weekday peak's 217.2, these are 0.93 and 1.03. The TRA0305
  base is the 2021–2025 average day and the TRA0308 base each year's own average hour, so
  the two scales match only roughly.
- **Notes.** Note 1: "Indices show average daily flow on each weekday, relative to the average
  daily flow over the whole year for that combination of vehicle type and road type." Note 3
  flags years "affected by the coronavirus (COVID-19) pandemic".

## Defects noticed

- **The index base is not stated for hourly values.** Note 1 describes daily indices, but the
  tables are hourly. The 24 hourly values for each day average to 101.3 (Monday) to 110.2
  (Friday), 91.4 (Saturday) and 81.3 (Sunday) in 2025, so 100 appears to be the average hour of
  the year. This is the reader's arithmetic and reading. A later check found all 168 values of
  a year average to 100 within rounding (99.89–100.00) in every series and year read, which
  fits that reading closely; the workbook still does not state it.
- **No counts and no counter numbers.** The workbooks give no sample of counters, sites or road
  types behind the indices, so absolute flows cannot be recovered.
- **All roads pooled.** Motorways, A roads and minor roads are averaged together; a single
  street's profile may differ.
- **No pedestrians or cycles.** Only motor vehicles are indexed.
