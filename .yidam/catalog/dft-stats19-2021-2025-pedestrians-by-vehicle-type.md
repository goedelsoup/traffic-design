---
name: "Department for Transport — road safety open data (STATS19), collision, vehicle and casualty files 2021–2025, pedestrian casualties by striking vehicle type"
description: "Police-recorded personal injury collisions on public roads in Great Britain, 2021–2025; the three files joined to count pedestrian casualties by the type and manoeuvre of the vehicle that struck them and by urban or rural area, for cars, taxis, vans, buses and trams; vans also grouped by make and model into size classes."
type: dataset
obtained: true
retrieved: 2026-10-01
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
for the last 5 years. The same release as
[the reversing extract](dft-stats19-2021-2025-reversing-pedestrians.md), which read the
vehicle and casualty files only; this entry adds the collision file.

## What was read

Every row of the three files, and the 2024 code list of the 2025 data guide.

- **Codes, data guide.** `vehicle_type` 8 = "Taxi/Private hire car", 9 = "Car", 19 = "Van /
  Goods 3.5 tonnes mgw or under". `urban_or_rural_area` 1 = "Urban", 2 = "Rural".
  `casualty_severity` 1 = "Fatal". `vehicle_manoeuvre` 1 = "Reversing".
  `pedestrian_location` 6 = "On footway or verge".
- **Join.** Pedestrian casualties (`casualty_class` 3) joined to the vehicle row by
  `collision_index` and `vehicle_reference`, and to the collision row by `collision_index`.
  All 94,398 matched.
- **Counts by the reader, pedestrian casualties 2021–2025, by type of striking vehicle.**

  | | car | taxi or private hire | van, 3.5 t or under |
  |---|---:|---:|---:|
  | all | 69,475 | 3,108 | 7,109 |
  | fatal | 1,243 | 43 | 196 |
  | urban | 60,642 | 2,976 | 5,772 |
  | fatal, urban | 835 | 26 | 132 |
  | vehicle reversing | 4,220 | 257 | 890 |
  | on footway or verge | 7,198 | 240 | 1,280 |
  | on footway or verge, vehicle reversing | 1,006 | 43 | 203 |

  The remaining 14,706 were struck by other vehicle types. A later reading (2026-10-03)
  counted `vehicle_type` 11 "Bus or coach (17 or more pass seats)": 3,217 pedestrians struck,
  102 killed; urban 2,997 and 88; rural 220 and 14. `vehicle_type` 10 "Minibus (8 - 16
  passenger seats)" struck 213, 10 killed. Pedal cyclists (`casualty_type` 1, `casualty_class`
  1) hurt in two-vehicle collisions whose other vehicle was a bus or coach: 1,123, 13 killed,
  1,011 urban; a car 56,333, urban 47,603; a taxi 2,705, urban 2,605. Van-struck casualties by year,
  2021 to 2025: 1,347, 1,427, 1,429, 1,392, 1,514.
  A further reading counted `vehicle_type` 18 "Tram": 39 pedestrians struck, 3 killed; 37
  urban, 2 rural. By the collision's `speed_limit`: 20 mph, 11 struck, none killed; 30 mph, 27
  struck, 3 killed; 50 mph, 1 struck. Cars at 30 mph struck 49,081 pedestrians and killed 669.
  Fisher's exact test by the reader, fatal against not, tram against car: all limits
  p = 0.033; 30 mph only p = 0.006.
- **Vans by make and model.** A later reading took `generic_make_model` from the vehicle file
  and grouped van models (`vehicle_type` 19) into three size classes. The grouping is the
  reader's own:
  - Small, car-derived: Transit Connect, Partner, Berlingo, Combo, Caddy and Caddy Maxi,
    Kangoo, NV200, Transit Courier, Doblo, Citan, Bipper.
  - Mid: Transit Custom, Vivaro, Trafic, Transporter, Vito, Expert, Dispatch, Proace, Hiace.
  - Large: Transit, Sprinter, Crafter, Master (Renault and Renault Trucks), Movano, Daily,
    Relay, Boxer, Ducato, NV400, TGE, Deliver.

  `generic_make_model` was "-1" for 1,564 van-struck pedestrians, and 26 rows were "MAKE AND
  MODEL REDACTED". Pickups coded as vans (Ranger, L200, D-Max, Navara) and other models fall
  into neither class.

  | striking vehicle | pedestrians | fatal | fatal share |
  |---|---:|---:|---:|
  | car | 69,475 | 1,243 | 1.79% |
  | small van | 1,009 | 24 | 2.38% |
  | mid van | 1,810 | 51 | 2.82% |
  | large van | 2,429 | 84 | 3.46% |
  | van, other or unknown model | 1,861 | 37 | 1.99% |

  Mantel–Haenszel odds ratios for a fatal outcome against car, with Robins–Breslow–Greenland
  95% intervals, were computed by the reader. The strata are speed limit × urban/rural ×
  dark/daylight × casualty age band (0–15, 16–64, 65+, unknown) × manoeuvre (going ahead,
  reversing, other). Results: small 1.16 (0.75–1.81), mid 1.57 (1.15–2.14), large 1.90
  (1.49–2.42). Large against small, on the same strata (with manoeuvre split as going ahead or
  reversing): 2.07 (1.19–3.60). All vans against car on those strata: 1.49 (1.26–1.75); crude
  1.56 (1.34–1.81).

  Going ahead on urban 30 mph roads, fatal over struck: car 447/24,452, small 10/288, mid
  12/451, large 21/589.

- **At signals, by manoeuvre and light.** A later reading (2026-10-03) took pedestrian
  casualties in collisions with `junction_control` 2 "Auto traffic signal" at a junction
  (`junction_detail` 13, 16, 17 or 19), in daylight (`light_conditions` 1) or "Darkness -
  lights lit" (4), by the striking vehicle's `vehicle_manoeuvre`, any vehicle type: 7 "Turning left" or 9
  "Turning right" as turning, 19 "Going ahead". Killed or seriously injured over struck, then
  killed:

  | Speed limit | Turning, dark lit | Turning, daylight | Going ahead, dark lit | Going ahead, daylight |
  |---|---|---|---|---|
  | 20 mph | 77 / 180; 3 | 99 / 285; 7 | 231 / 509; 12 | 295 / 881; 10 |
  | 30 mph | 158 / 462; 8 | 252 / 763; 15 | 488 / 1,085; 37 | 709 / 2,107; 37 |
  | 40–70 mph | 10 / 27; 3 | 15 / 55; 1 | 88 / 139; 17 | 93 / 225; 9 |

  Odds of KSI, lit darkness against daylight, Mantel–Haenszel over the three limit groups by
  the reader: turning 1.16 (0.95–1.42), going ahead 1.68 (1.49–1.89), all manoeuvres 1.49
  (1.36–1.62). Crude ratio of the two odds ratios, turning against going ahead, 0.69
  (0.55–0.87), Woolf interval.

## Motorcycles against cars: overtaking and masking

A later reading compared pedestrians struck by a motorcycle (`vehicle_type` 2, 3, 4, 5, 23
and 97; 4,231 pedestrians) with those struck by a car (9; 69,475). Unknown codes (99, −1,
and 0 or 9 for movement) were dropped from each share's base. Mantel–Haenszel odds ratios
(OR) are stratified by speed limit × urban or rural area.

| Measure (striking vehicle) | Motorcycle | Car | MH OR |
|---|---|---|---|
| Overtaking (`vehicle_manoeuvre` 13, 14, 15) | 570 of 3,677 (15.5%) | 1,705 of 63,783 (2.7%) | 6.95 (6.25–7.72) |
| Overtaking a stationary vehicle on its offside (14) | 326 (8.9%) | 1,072 (1.7%) | 5.94 (5.20–6.79) |
| Overtaking a moving vehicle on its offside (13) | 136 (3.7%) | 226 (0.4%) | 10.74 (8.56–13.47) |
| Overtaking on the nearside (15) | 108 (2.9%) | 407 (0.6%) | 4.99 (3.99–6.22) |
| Changing lane (11, 12) | 8 (0.2%) | 216 (0.3%) | 0.69 (0.34–1.39) |
| Going ahead (19) | 2,623 (71.3%) | 38,328 (60.1%) | 1.78 (1.66–1.92) |
| Pedestrian masked by a parked or stationary vehicle (`pedestrian_movement` 2, 4, 6) | 650 of 3,004 (21.6%) | 6,144 of 51,383 (12.0%) | 1.96 (1.79–2.15) |
| Masked, striking vehicle going ahead only | 289 of 1,704 (17.0%) | 3,674 of 25,179 (14.6%) | 1.11 (0.97–1.26) |
| Crossing from the driver's offside (3, 4), of those crossing (1–4) | 966 of 2,745 (35.2%) | 17,375 of 43,040 (40.4%) | 0.78 (0.72–0.85) |

Masked share by manoeuvre: overtaking a stationary vehicle, 55.1% of motorcycle and 49.0% of
car cases; going ahead, 15.9% and 13.2%. Manoeuvre was 99 (unknown) for 10.1% of the
motorcycles and 4.9% of the cars.

## Defects noticed

- **No exposure.** The files hold no vehicle miles. Any rate needs vehicle miles
  from elsewhere, which do not separate taxis from cars; see
  [TRA0101 and TRA0104](dft-tra0101-tra0104-vehicle-miles.md).
- **One vehicle per casualty.** Each casualty row carries a single `vehicle_reference`, so a
  pedestrian in a multi-vehicle collision is counted against one vehicle only.
- **The join is the reader's reading.** As in the reversing extract, that `vehicle_reference`
  on a pedestrian casualty names the striking vehicle is the usual reading of STATS19, not a
  quoted sentence.
- **Make and model are not size.** The files carry no mass, length or front height. The size
  classes stand in for them, and within a class models vary.
- **Severity recording changed.** Only fatal and total counts are used here, which the change
  to injury-based severity reporting does not alter.
