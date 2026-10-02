---
name: "Department for Transport — TRA0307, traffic distribution by time of day and day of the week on all roads in Great Britain, annual from 2008"
description: "Hourly motor traffic indices for each day of the week, Great Britain, 2008–2025, from the National Road Traffic Survey; road traffic estimates table, last updated May 2026."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a0b7e78c510c3913d8267ce/tra0307-traffic-distribution-by-time-of-day.ods
    description: ODS workbook, as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-traffic-estimates-tra
    description: gov.uk statistical data set page (Road traffic estimates (TRA))
---

Department for Transport, Road Traffic Statistics, *TRA0307: Traffic distribution by time of
day and day of the week on all roads in Great Britain, annual from 2008*. The cover sheet gives the data
source as "Department for Transport National Road Traffic Survey" and "Last updated: May 2026".

**What was read:** the cover sheet, the Notes sheet and sheet TRA0307 in full, years 2021–2025
used. The historic sheet, from 2006, was not used.

- Sheet TRA0307 heading: "Values in this table will not sum as they are indices." Each row is
  a year and an hour ("00:00 to 01:00" … "23:00 to 00:00"), units "Index number", columns
  Monday to Sunday.
- Note 1: "Indices show average daily flow on each weekday, relative to the average daily flow
  over the whole year for that combination of vehicle type and road type." The note is worded
  for daily flows; it does not say what 100 means for an hour. The 168 values for 2025 average
  99.99 by this catalog's arithmetic, so 100 appears to be the average hour of the week.
- Note 3, on 2020–2021: "These figures are affected by the coronavirus (COVID-19) pandemic."

Selected 2025 values:

| 2025 | Tue | Fri | Sat | Sun |
|---|---:|---:|---:|---:|
| 02:00 to 03:00 | 6.5 | 7.5 | 9.4 | 10.0 |
| 03:00 to 04:00 | 7.8 | 8.5 | 8.8 | 8.4 |
| 06:00 to 07:00 | 97.5 | 83.8 | 35.1 | 23.9 |
| 08:00 to 09:00 | 195.9 | 177.0 | 100.9 | 62.1 |
| 12:00 to 13:00 | 149.4 | 177.8 | 186.2 | 176.3 |
| 16:00 to 17:00 | 209.8 | 209.6 | 154.4 | 151.0 |
| 23:00 to 00:00 | 21.2 | 33.1 | 36.2 | 21.1 |

## Defects noticed

- **Motor traffic only.** The indices are for motor vehicles; pedestrians and cyclists are not
  in this table.
- **Index, not volume.** No vehicles per hour are given, only shares relative to an average.
- **Note wording.** Note 1 describes daily, not hourly, indices.
