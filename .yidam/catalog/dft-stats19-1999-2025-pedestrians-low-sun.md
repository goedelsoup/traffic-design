---
name: "Department for Transport — road safety open data (STATS19), 1979 to latest year files, daylight pedestrian casualties by the sun's height and the striking driver's heading, 1999–2025"
description: "Police-recorded pedestrian casualties in Great Britain, 1999–2025, in daylight and fine weather, struck by a vehicle travelling straight; the sun's elevation and azimuth computed by the reader from each collision's position, date and time and compared with the vehicle's compass heading; an out-of-sample replication on 2005–2020 of the 2021–2025 reading, with the primary comparison set before the data were read."
type: dataset
obtained: true
retrieved: 2026-10-15
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-1979-latest-published-year.csv
    description: collision file, 1979 to latest published year, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-1979-latest-published-year.csv
    description: vehicle file, 1979 to latest published year, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-1979-latest-published-year.csv
    description: casualty file, 1979 to latest published year, as read
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
from 1979 to the latest published year. The method is that of
[pedestrians by sun and heading, 2021–2025](dft-stats19-2021-2025-pedestrians-low-sun.md),
applied by the same code to every year with a position recorded.

## What was read

The same fields and filters as the 2021–2025 entry: collisions with `light_conditions` 1
"Daylight" and `weather_conditions` 1 or 4 (fine, with or without high winds), with
`latitude`, `longitude`, `date`, `time` and `urban_or_rural_area`; vehicles whose
`vehicle_direction_from` and `vehicle_direction_to` are both compass points 1–8 and opposite,
heading `vehicle_direction_to`; pedestrian casualties (`casualty_class` 3) joined to that
vehicle by `collision_index` and `vehicle_reference`, with `casualty_severity` and
`casualty_adjusted_severity_serious`. Years 1999–2025 were kept; 2,584,785 collisions passed
the light, weather and position filters. Counts are this catalog's own tally.

The sun's position used the NOAA low-precision formula, with clock time taken as UK civil
time (British Summer Time from the last Sunday of March to the last Sunday of October).
"Into" the sun means the sun's azimuth within 45° of the heading, "behind" 135° or more.

**Set before the data were read:** the primary test is the odds of death, into against
behind, with the sun 0–15° high, in 2005–2020. Those years do not overlap the 2021–2025
reading, and 15° was that reading's first band. Everything else below is secondary.

## Check against the 2021–2025 entry

The same code on 2021–2025 gives 69 killed of 3,262 into the sun and 37 of 2,479 behind at
0–15°, against 68 of 3,255 and 37 of 2,476 in the earlier entry; odds ratio 1.43
(0.95–2.13) against 1.41 (0.94–2.11). Over 30°, 0.94 (0.65–1.34) against 0.93.

## Pedestrians struck, 2005–2020

Killed / struck (share killed; share killed or seriously injured using the adjusted serious
probabilities):

| Sun elevation | Into the sun | Side | Behind |
|---|---|---|---|
| 0–15° | 252 / 16,024 (1.57%; 30.1%) | 350 / 27,879 (1.26%; 28.5%) | 159 / 13,102 (1.21%; 28.8%) |
| 15–30° | 223 / 15,831 (1.41%; 29.2%) | 355 / 29,408 (1.21%; 28.4%) | 179 / 13,988 (1.28%; 28.8%) |
| Over 30° | 262 / 19,794 (1.32%; 28.6%) | 520 / 37,689 (1.38%; 28.3%) | 263 / 18,396 (1.43%; 28.7%) |

Odds ratios for death, into against behind, Woolf 95% intervals, by the reader:

- **Primary, 0–15°: 1.30 (1.07–1.59).** Mantel–Haenszel over year: 1.30 (1.06–1.58); over
  year × urban or rural: 1.29 (1.05–1.57).
- 0–30°: 1.20 (1.04–1.38). Over 30°: 0.92 (0.78–1.10); over year × area 0.91 (0.77–1.09).
- 0–15°, urban: 1.24 (0.99–1.56), 186 / 13,956 against 124 / 11,506; rural: 1.47
  (0.97–2.23), 66 / 2,068 against 35 / 1,595.
- Into the sun at 0–15° against into the sun above 30°: 1.19 (1.00–1.42).

## Pooled 2005–2025 and other periods

Pooled 2005–2025, 0–15°: 321 / 19,286 into against 196 / 15,581 behind, 1.33 (1.11–1.59);
over year × area 1.32 (1.10–1.57). Over 30°: 0.93 (0.79–1.08). Urban 1.28 (1.04–1.57),
rural 1.47 (1.02–2.12).

By five-year block, 0–15°, over year × area: 2005–2009 1.08 (0.79–1.48), 2010–2014 1.45
(1.01–2.09), 2015–2020 1.43 (0.99–2.07). In 1999–2004: 153 / 9,839 against 125 / 8,345,
1.04 (0.82–1.32); over 30°, 0.79 (0.63–0.98). These splits were looked at after the primary
result.

## Defects noticed

- **The full-history file does not exactly reproduce the five-year file.** On the same
  years and code, a few casualties differ (3,262 against 3,255 into the sun at 0–15°). DfT
  publishes a historical revisions file; the difference was not traced.
- **Adjusted severity is sparse before 2004.** In 1999–2004 the adjusted serious probability
  is present for about one casualty in six, so the killed-or-serious shares are given only
  from 2005.
- **Sun, not glare.** As in the 2021–2025 entry: nothing records cloud, the sun's visibility
  past buildings or trees, a visor, or whether the driver was dazzled. Contributory factors
  ("dazzling sun") are not in the open files.
- **Heading in eight points; clock time assumed civil time; no exposure.** As in the
  2021–2025 entry.
- **The weaker early years were not planned.** The split by period is post hoc, and the
  early null may reflect coding, position precision or a real change; it was not examined.
