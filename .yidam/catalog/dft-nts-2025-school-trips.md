---
name: "Department for Transport — National Travel Survey tables NTS0502 and NTS0613 (England, to 2025)"
description: "Two National Travel Survey data tables for England, last updated 10 September 2026: weekday trip start time by trip purpose (NTS0502) and trips to and from school by main mode and age (NTS0613); the 2025 rows read from the gov.uk ODS files."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a9ecdd5474b8101ece46434/nts0502.ods
    description: NTS0502 ODS workbook, as read
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a9ed1b32f184e71435555ec/nts0613.ods
    description: NTS0613 ODS workbook, as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/nts05-trips
    description: gov.uk statistical data set page for NTS05
---

Department for Transport, *National Travel Survey*, tables NTS0502 ("Trip start time by trip
purpose (Monday to Friday only): England, 2002 onwards") and NTS0613 ("Trips to and from
school by main mode and age: England, 1995 onwards"). Accredited Official Statistics; both
workbooks state "Last updated: 10 September 2026". Titles and dates are from the workbooks'
cover sheets.

**What was read:** the cover, notes and data sheets of both workbooks; the 2025 rows are
quoted, with 2024 and 2015–2019 checked for stability.

- NTS0502b, 2025, share of each purpose's weekday trips by start hour: education 37% at
  08:00–08:59 and 35% at 15:00–15:59; escort education 40%, 9% at 14:00–14:59 and 31% at
  15:00–15:59; commuting 16% at 07:00, 12% at 08:00, 11% at 16:00 and 14% at 17:00; all
  purposes 13% at 08:00, 12% at 15:00 and 8% at 17:00. 2024 and 2015–2019 differ by a few
  points at most.
- NTS0502a, 2025, purpose mix of trips starting in the hour: 08:00–08:59 is 29% education and
  27% escort education; 15:00–15:59 is 29% and 23%; 17:00–17:59 is 2% and 3%.
- NTS0613a, 2025, trips to and from school, ages 5–16: walk 42%, pedal cycle 3%, car or van
  36%, private bus 4%, local bus 11%, surface rail 1%, other 2%. Ages 5–10: walk 47%, car or
  van 45%. Ages 11–16: walk 38%, car or van 27%, local bus 19%.
- NTS0613b–d, 2025, ages 5–16: average trip 2.3 miles and 19 minutes; 25% travel to school
  alone, 4% of those aged 5–10 and 47% of those aged 11–16.
- Note 3 of NTS0613: "Walk" includes non-motorised wheelchairs, prams, pushchairs, toy cycles,
  skates and non-motorised scooters.

**Defects noticed:**

- The cover sheets warn that in 2025 most diaries moved from paper to digital, which lowered
  recorded trips, "with the most notable impacts in short walks"; walk shares in 2025 may not
  be comparable with earlier years.
- The tables are shares, not counts at any site; they give no arrivals per hour at a school
  gate.
- Start times are by clock hour, so a pulse narrower than an hour is not visible.
