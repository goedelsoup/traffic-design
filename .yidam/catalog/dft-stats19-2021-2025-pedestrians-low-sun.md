---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, daylight pedestrian casualties by the sun's height and the striking driver's heading"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, in daylight and fine weather, struck by a vehicle travelling straight; the sun's elevation and azimuth computed by the reader from each collision's position, date and time, and compared with the vehicle's compass heading; deaths and adjusted serious injuries by whether the driver faced the sun."
type: dataset
obtained: true
retrieved: 2026-10-03
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: collision file, last 5 years, as read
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

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
for the last 5 years; the same release as
[pedestrian casualties by vehicle manoeuvre](dft-stats19-2021-2025-reversing-pedestrians.md),
whose scope statement ("personal injury collisions on public roads that are reported to the
police") applies here too.

## What was read

Collisions with `light_conditions` 1 "Daylight" and `weather_conditions` 1 "Fine no high
winds" or 4 "Fine + high winds": `latitude`, `longitude`, `date` (DD/MM/YYYY), `time`
(HH:MM), `urban_or_rural_area` and `speed_limit`. Vehicles with `vehicle_direction_from` and
`vehicle_direction_to` both in 1 "North" to 8 "North West" and opposite each other, taken as
travelling straight with heading `vehicle_direction_to`. Pedestrian casualties
(`casualty_class` 3) joined to that vehicle by `collision_index` and `vehicle_reference`,
with `casualty_severity` and `casualty_adjusted_severity_serious`. Counts are this catalog's
own tally.

The reader's method, not the data's: the clock time was taken as UK civil time, with British
Summer Time from 01:00 on the last Sunday of March to 01:00 on the last Sunday of October,
and converted to UTC. The sun's elevation and azimuth came from a standard low-precision
solar-position formula, checked against London at midsummer noon (61.9°, 178.8°) and at
sunrise and sunset. "Into" the sun means the azimuth within 45° of the heading, "behind"
135° or more from it, and "side" the rest.

## Pedestrians struck, by sun elevation and heading

Killed / struck, with the share killed and the share killed or seriously injured using the
adjusted serious probabilities:

| Sun elevation | Into the sun | Side | Behind |
|---|---|---|---|
| 0–15° | 68 / 3,255 (2.09%; 32.2%) | 67 / 5,279 (1.27%; 29.9%) | 37 / 2,476 (1.49%; 31.0%) |
| 15–30° | 78 / 3,579 (2.18%; 32.6%) | 98 / 6,397 (1.53%; 30.1%) | 48 / 3,120 (1.54%; 30.8%) |
| Over 30° | 64 / 4,141 (1.55%; 32.6%) | 110 / 7,542 (1.46%; 30.7%) | 60 / 3,625 (1.66%; 32.5%) |

Odds ratios for death, into against behind, Woolf 95% intervals, by the reader: elevation
0–15°, 1.41 (0.94–2.11); 0–30°, 1.42 (1.08–1.85); over 30°, 0.93 (0.65–1.33). At 0–15°,
into against behind: urban 1.43 (0.89–2.31), 49 / 2,808 against 26 / 2,125; rural 1.37
(0.64–2.92), 19 / 447 against 11 / 351. Into the sun at 0–15° against into the sun above
30°: 1.36 (0.96–1.92).

## Defects noticed

- **Sun, not glare.** Fine weather is not a clear sky. Nothing records cloud, the sun's
  visibility past buildings or trees, a visor, or whether the driver was dazzled.
- **Heading in eight points.** Compass codes are 45° apart, so "into the sun" is coarse, and a
  vehicle on a bend may face away from its coded direction.
- **The 30° band was chosen after the 15° one.** The 0–15° comparison was set first; pooling
  to 30° followed seeing the 15–30° row.
- **Clock time assumed civil time.** The guide gives the format, not the time zone.
- **No exposure.** These are casualty mixes, not risks per trip.
