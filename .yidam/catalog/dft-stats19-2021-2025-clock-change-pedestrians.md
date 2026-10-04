---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, weekday pedestrian casualties either side of the clock changes, by clock hour"
description: "Police-recorded weekday pedestrian casualties and collisions in Great Britain, 2021–2025, in the three weeks before and after each clock change, at the clock hour that changes between light and dark and at control hours that do not; by speed limit and casualty age."
type: dataset
obtained: true
retrieved: 2026-10-03
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: collision file, last 5 years, as read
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

Department for Transport, *Road safety open data*, the collision and casualty files for the
last 5 years; the same release as
[pedestrian casualties by vehicle manoeuvre](dft-stats19-2021-2025-reversing-pedestrians.md),
whose scope statement ("personal injury collisions on public roads that are reported to the
police") applies here too.

## What was read

Every collision row's `date`, `time`, `speed_limit` and `light_conditions`; every casualty
row's `casualty_class`, `casualty_severity` and `age_of_casualty`, joined by
`collision_index`. Pedestrians are `casualty_class` 3. Darkness is `light_conditions` 4
"Darkness - lights lit" to 7 "Darkness - lighting unknown". The hour is the first two digits
of `time`. Counts are this catalog's own tally.

The reader took the clocks to change on the last Sunday of March and of October, the
practice in Great Britain. Each window is the 21 days before and the 21 days after the
change, Monday to Friday only, pooled over 2021–2025. The switch hour is the clock hour that
crosses between light and dark: 17:00 in autumn and 19:00 in spring. The control hours are
an earlier hour pair that stays light (14:00–15:59 in autumn, 15:00–16:59 in spring) and a
later pair that stays dark (19:00–20:59 in autumn, 21:00–22:59 in spring).

## Pedestrian casualties, before and after

| | Before | After | After / before |
|---|---:|---:|---:|
| Autumn, 17:00 hour | 334 | 660 | 1.98 |
| Autumn, light control | 866 | 941 | 1.09 |
| Autumn, dark control | 473 | 521 | 1.10 |
| Spring, 19:00 hour | 259 | 143 | 0.55 |
| Spring, light control | 1,010 | 701 | 0.69 |
| Spring, dark control | 179 | 223 | 1.25 |

In the switch hour, collisions coded dark were 16% of all collisions before the autumn change
and 91% after; 93% before the spring change and 31% after.

The reader divided the switch hour's ratio by the geometric mean of the two control ratios: autumn
1.81, spring 0.59. By speed limit, autumn: 20 and 30 mph, 313 to 612 (1.96), relative to
controls 1.78; 40 mph and over, 21 to 48 (2.29), relative to controls 2.22. Spring: 20 and 30
mph 240 to 135, relative 0.60; 40 mph and over 19 to 8, relative 0.47.

All collisions, any road user, autumn switch hour: 20 and 30 mph 1,324 to 1,889, relative to
controls 1.42; 40 mph and over 514 to 809, relative 1.64.

Collisions with a pedestrian casualty in the autumn switch hour after the change, by
`light_conditions` (4 lights lit, 5 lights unlit, 6 no lighting, 7 lighting unknown): 20 and
30 mph, 468 / 13 / 22 / 40; 40 mph and over, 23 / 0 / 19 / 3. So of those coded dark, 86% on
20 and 30 mph roads were lit (93% where lighting was known), and 51% on roads of 40 mph and
over. Before the change the same hour held 47 such collisions coded dark on 20 and 30 mph
roads and 1 on faster roads.

Approximate 95% intervals for the autumn pedestrian ratios relative to controls, treating
each count as Poisson on the log scale: 20 and 30 mph 1.78 (1.52–2.09); 40 mph and over 2.22
(1.23–4.02). The pedestrian ratio over the all-collision ratio is 1.25 on 20 and 30 mph roads
and 1.35 on faster roads.

Weekday pedestrian casualties at all hours: autumn 4,581 before and 5,423 after; spring 4,171
before and 3,456 after.

## Who was hurt in the switch hour

| | Autumn before | Autumn after | Spring before | Spring after |
|---|---:|---:|---:|---:|
| Pedestrian casualties | 334 | 660 | 259 | 143 |
| Aged under 16 | 100 (30%) | 111 (17%) | 39 (15%) | 35 (24%) |
| Aged 16–64 | 193 (58%) | 410 (62%) | 183 (71%) | 95 (66%) |
| Aged 65 and over | 33 (10%) | 123 (19%) | 32 (12%) | 11 (8%) |
| Age unknown | 8 | 16 | 5 | 2 |
| Killed or seriously injured | 87 | 250 | 93 | 41 |
| Killed | 2 | 16 | 6 | 0 |

## Lit against unlit darkness, twilight hours

A later reading took every collision in the clock hours 06, 07, 08, 16, 17, 18 and 19, the
hours that are light in some seasons and dark in others, with `light_conditions` 1
"Daylight", 4 "Darkness - lights lit", 5 "Darkness - lights unlit" or 6 "Darkness - no
lighting" (7, lighting unknown, and −1 dropped). The outcome is whether any casualty was a
pedestrian. Codes 5 and 6 are grouped as unlit.

| Limit | Daylight | Dark, lit | Dark, unlit (5 and 6) |
|---|---:|---:|---:|
| 20 mph | 6,527 / 26,149 (25.0%) | 2,632 / 9,023 (29.2%) | 183 / 483 (37.9%) |
| 30 mph | 17,551 / 79,900 (22.0%) | 7,709 / 28,292 (27.2%) | 643 / 2,257 (28.5%) |
| 40 mph | 982 / 13,484 (7.3%) | 467 / 3,965 (11.8%) | 107 / 1,159 (9.2%) |
| 50 mph | 170 / 6,785 (2.5%) | 67 / 1,354 (4.9%) | 72 / 1,199 (6.0%) |
| 60 mph | 410 / 18,012 (2.3%) | 34 / 1,046 (3.3%) | 209 / 5,443 (3.8%) |
| 70 mph | 77 / 8,046 (1.0%) | 26 / 1,793 (1.5%) | 56 / 1,899 (2.9%) |

Computed here, odds that a collision involves a pedestrian (Mantel–Haenszel across speed
limit × urban or rural × clock hour, Robins–Breslow–Greenland intervals): lit darkness
against daylight 1.52 (1.48–1.56); unlit against daylight 1.97 (1.83–2.11); unlit against
lit directly 1.33 (1.23–1.44). On 20 and 30 mph roads, unlit against lit 1.31
(1.20–1.43); on 50–70 mph roads 1.63 (1.28–2.08). Split by code: 5 "lights unlit" against
lit 1.39 (1.24–1.56); 6 "no lighting" against lit 1.30 (1.17–1.44).

## Defects noticed

- **No exposure.** No count of people walking in any hour. The control hours stand in for a
  change in walking over the six weeks; they cannot show a change confined to the switch hour.
- **Holidays.** Autumn half-term and, in some years, Easter fall in these windows, unevenly
  between before and after. The spring light control falls by about a third, which suggests
  school holidays after the change. That is the reader's reading, not the data's.
- **Darkness is the officer's code.** Light is recorded at the scene, not computed from the
  sun.
- **Small cells.** Roads of 40 mph and over, and deaths, rest on a few dozen cases or fewer.
- **Severity is the police record.** KSI uses `casualty_severity`, not the adjusted columns.
