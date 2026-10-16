---
name: "Department for Transport — road safety open data (STATS19), 1979 to latest year files, daylight pedestrian casualties by the sun's height and the striking driver's heading, 1999–2025"
description: "Police-recorded pedestrian casualties in Great Britain, 1999–2025, in daylight and fine weather, struck by a vehicle travelling straight; the sun's elevation and azimuth computed by the reader from each collision's position, date and time and compared with the vehicle's compass heading; an out-of-sample replication on 2005–2020 of the 2021–2025 reading, with the primary comparison set before the data were read; and the same comparison in daylight rain, where the sun is less often visible."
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

## Is the early null real?

A later reading asked whether the low ratio before 2010 is a change or noise. The test set
before running was the ratio of the 0–15° odds ratios between periods. The other checks
followed.

- **Between periods.** 1999–2009 against 2010–2025: 1.05 (240 / 15,796 against 194 / 13,447)
  and 1.46 (234 / 13,329 against 127 / 10,479), ratio 1.38 (1.03–1.85), p = 0.03; but that
  split was chosen after seeing the five-year blocks. Split at 2005, the boundary set before
  the first reading: 1.04 and 1.33, ratio 1.28 (0.95–1.72), p = 0.11. Over 30°, 1999–2009
  against 2010–2025: 0.86 and 0.91, ratio 1.06 (0.82–1.37).
- **By three-year block.** The 0–15° odds ratio, centred years 2000 to 2024: 0.90, 1.18,
  1.07, 1.57, 1.60, 1.09, 1.51, 1.03, 1.69. Cochran's Q is 8.5 on 8 degrees of freedom. An
  inverse-variance trend over the blocks is ×1.17 per decade (0.97–1.41), p = 0.09. Over 30°:
  Q 5.3 on 8, trend ×1.04 (0.89–1.22).
- **Whole period.** 1999–2025, 0–15°: 474 / 29,125 into against 321 / 23,926 behind, crude
  1.22; Mantel–Haenszel over year × urban or rural, 1.20 (1.04–1.39). Over 30°: 0.88 crude,
  0.87 (0.77–0.99).
- **Clock convention.** Reading the clock time as GMT all year, rather than civil time,
  moves 1999–2004 at 0–15° from 1.04 to 1.11 (0.87–1.41) and 2010–2025 from 1.46 to 1.55.
  Pedestrian casualties by clock hour in the four weeks either side of the spring change
  shift the same way in 1999–2009 and 2010–2025; the 08:00 hour, for example, goes from 12.2%
  to 6.4% and from 13.5% to 6.9%.
- **Recording.** Of pedestrians struck in daylight and fine weather, the collision had a
  position for 99.4% or more in every year from 1999. The share struck by a vehicle coded as
  travelling straight fell from 86.9% in 1999 to 81.0% in 2009, 72.4% in 2020 and 65.2% in
  2025; the share with an unknown direction rose from about 3% to 13%, mostly from 2017.

## Fine against rain at the same sun geometry

A third reading kept daylight collisions in rain as well: `weather_conditions` 2 "Raining no
high winds" or 5 "Raining + high winds", beside 1 and 4 for fine. The sun's position and
"into" or "behind" were computed the same way whether or not the sun could be seen. Set
before running: the primary test is the ratio of the 0–15° odds ratios, fine over rain,
1999–2025, each Mantel–Haenszel over year × urban or rural; the other bands and the heading
comparison are secondary.

| Sun elevation | Fine: into against behind | Rain: into against behind | Fine over rain |
|---|---|---|---|
| 0–15° | 1.20 (1.04–1.39); 474 / 29,125 against 321 / 23,926 | 0.69 (0.43–1.11); 32 / 2,886 against 44 / 2,808 | 1.74 (1.06–2.84), p = 0.03 |
| 15–30° | 1.19 (1.03–1.38); 445 / 28,561 against 335 / 25,539 | 1.10 (0.68–1.78); 37 / 2,731 against 33 / 2,563 | 1.08 (0.66–1.78) |
| Over 30° | 0.87 (0.77–0.99); 473 / 35,843 against 505 / 33,676 | 1.62 (0.94–2.80); 36 / 2,653 against 21 / 2,521 | 0.54 (0.31–0.94) |

By heading alone, with the sun over 30°: vehicles heading S, SE or SW against N, NE or NW,
fine 0.93 (0.83–1.03), 655 / 49,827 against 680 / 48,015; rain 1.44 (0.96–2.17), 59 / 3,696
against 40 / 3,631.

## Defects noticed

- **Rain is not overcast.** A daylight collision coded as raining may still have had the sun
  visible at times, and a dry, overcast day is coded fine; rain marks a sun less often seen,
  not an unseen one. Rain also wets the road, though that applies to both directions alike.
- **The rain cells are small.** 76 deaths at 0–15°; the rain odds ratios move widely between
  bands.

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
- **The weaker early years were not planned.** The split by period is post hoc; the later
  reading above examines it.
- **The clock-hour check is confounded.** The four weeks after the spring change often take in
  the Easter school holidays, which alone would thin the 08:00 and 15:00 hours; the check
  shows only that both periods behave alike, not which clock either used.
- **The selection into "straight" changed.** As the straight share fell, which pedestrians
  enter the comparison may have changed too; that was not examined.
