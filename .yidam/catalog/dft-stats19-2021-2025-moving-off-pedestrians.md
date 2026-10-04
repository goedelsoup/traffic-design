---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, pedestrians and cyclists struck by a vehicle moving off"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, whose striking vehicle's manoeuvre was coded 'Moving off', by type of vehicle, fatality, point of impact, where the pedestrian was and the crossing facility nearby; against going ahead and all manoeuvres; and cyclist casualties in two-vehicle collisions with a vehicle moving off."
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
for the last 5 years; the same release as
[pedestrian casualties by vehicle manoeuvre](dft-stats19-2021-2025-reversing-pedestrians.md),
whose scope statement ("personal injury collisions on public roads that are reported to the
police") applies here too.

## What was read

Every pedestrian casualty row's `casualty_severity`, `pedestrian_location`,
`age_band_of_casualty` and `collision_year`, joined to its vehicle row by `collision_index`
and `vehicle_reference` for `vehicle_type`, `vehicle_manoeuvre` and `first_point_of_impact`,
and to its collision row by `collision_index` for `pedestrian_crossing` and
`junction_detail`. All 94,398 pedestrian casualties matched. For cyclists, every casualty with
`casualty_type` 1 and `casualty_class` 1 in a collision of exactly two vehicles, joined to the
other vehicle. Counts are this catalog's own tally.

Code labels, from the data guide, sheet `2024_code_list`:
- `vehicle_manoeuvre` 5 "Moving off"; 19 "Going ahead"; 7 "Turning left".
- `vehicle_type` 8 "Taxi/Private hire car"; 9 "Car"; 19 "Van / Goods 3.5 tonnes mgw or
  under"; 20 "Goods over 3.5t. and under 7.5t"; 21 "Goods 7.5 tonnes mgw and over"; 98 "Goods
  vehicle - unknown weight"; 10 "Minibus (8 - 16 passenger seats)"; 11 "Bus or coach (17 or
  more pass seats)". Grouped here as car (8, 9), van (19), goods over 3.5 t (20, 21, 98) and
  bus (10, 11).
- `first_point_of_impact` 0 "Did not impact"; 1 "Front"; 2 "Back"; 3 "Offside"; 4
  "Nearside".
- `pedestrian_location` 1 "Crossing on pedestrian crossing facility"; 4 "Crossing elsewhere
  within 50m. of pedestrian crossing"; 5 "In carriageway, crossing elsewhere"; 6 "On footway
  or verge"; 9 "In carriageway, not crossing".
- `pedestrian_crossing` 0 "No physical crossing facility within 50m"; 13 "Zebra crossing";
  14 "Pedestrian light crossing (pelican or puffin or toucan or similar)"; 15 "Pedestrian
  phase at traffic signal".
- `junction_detail` 0 "Not at junction or within 20 metres"; 13 "T or staggered junction";
  16 "Crossroads".
- `age_band_of_casualty` 11 "Over 75". `casualty_severity` 1 "Fatal".

## Pedestrian casualties, by striking vehicle and its manoeuvre

| Striking vehicle | Moving off | of which fatal | Going ahead | of which fatal | Any manoeuvre | of which fatal |
|---|---:|---:|---:|---:|---:|---:|
| Car | 5,433 | 25 | 39,717 | 1,035 | 72,583 | 1,286 |
| Van, 3.5 t or under | 475 | 8 | 3,459 | 133 | 7,109 | 196 |
| Goods over 3.5 t | 167 | 25 | 927 | 150 | 1,740 | 211 |
| Bus or minibus | 476 | 11 | 1,791 | 73 | 3,430 | 112 |
| Other | 352 | 5 | 6,256 | 89 | 9,536 | 119 |
| All | 6,903 | 74 | 52,150 | 1,480 | 94,398 | 1,924 |

Aged over 75, struck by a vehicle moving off: car 406, van 49, goods over 3.5 t 27, bus 39,
all 546.

## Goods vehicles over 3.5 t moving off: 167 pedestrian casualties

- **By weight.** Under 7.5 t (20): 39, 2 fatal. 7.5 t and over (21): 103, 21 fatal. Weight
  unknown (98): 25, 2 fatal.
- **First point of impact.** Front 95 (19 fatal); nearside 27 (2); offside 23 (3); did not
  impact 14 (0); back 8 (1).
- **Where the pedestrian was.** In carriageway, crossing elsewhere 47 (11 fatal); on a
  crossing facility 28 (4); on footway or verge 27 (0); within 50 m of a crossing 18 (7); in
  carriageway, not crossing 17 (0); unknown or other 14 (0); in centre of carriageway 10
  (2); in the zig-zag approach lines 5 (1).
- **Crossing facility within 50 m.** None 85; pedestrian light crossing 31; pedestrian phase
  at traffic signal 27; zebra 9; central refuge 8; other authorised person 5.
- **Junction.** Not at or within 20 m of a junction 71; T or staggered 53; crossroads 27;
  other or missing 16.
- **By year.** 32 in 2021, 29 in 2022, 24 in 2023, 44 in 2024, 38 in 2025.

- **By pedestrian age** (`age_of_casualty`, read later). 0–15: 14 (1 fatal); 16–59: 81 (4);
  60–69: 28 (7); 70 and over: 44 (13). A car moving off: 1,138 (5), 3,088 (9), 480 (2), 642
  (9), and 85 of unknown age (0). A bus or minibus moving off: 72 (0), 263 (4), 60 (3), 65
  (4), unknown 16 (0).
- **By pedestrian movement** (`pedestrian_movement`, read later). Crossing from the driver's
  nearside (1): 55 (15 fatal); from the offside (3): 29 (5); unknown or other (9): 49 (2);
  in carriageway, stationary (5): 13 (0); masked crossings (2, 4) and walking along (7, 8):
  18 (3). Car moving off: nearside 1,493 (5), offside 1,072 (3), unknown 1,569 (12).

Computed here (Woolf intervals; Mantel–Haenszel across the four age bands): fatal rather
than not, 60 and over against under 60, goods vehicle over 3.5 t 6.92 (2.45–19.5), car
2.98 (1.35–6.58), bus 4.91 (1.41–17.1). Goods vehicle against car, crude 37.5 (21.0–66.9),
adjusted for age 30.7 (16.4–57.2). Nearside against offside crossing, goods vehicle 1.80
(0.58–5.58), car 1.20 (0.29–5.02).

For comparison, of the 5,433 pedestrians struck by a car moving off, 3,569 were struck by its
front, 19 of them fatally.

## Cyclists in two-vehicle collisions with a vehicle moving off

| Other vehicle | All manoeuvres | of which fatal | Moving off | of which fatal | Turning left | of which fatal |
|---|---:|---:|---:|---:|---:|---:|
| Goods over 3.5 t | 1,305 | 48 | 100 | 3 | 159 | 15 |
| Car | 59,038 | 200 | 5,299 | 10 | 5,913 | 2 |

Of the 100 cyclists hurt by a goods vehicle over 3.5 t moving off, its first point of impact
was the front for 51 and the nearside for 25.

## Vehicles turning left, by the other party

A later reading took collisions in which exactly one vehicle row had `vehicle_manoeuvre` 7
"Turning left", the nearside turn in Great Britain, and that vehicle was a 21 "Goods 7.5
tonnes mgw and over", 20 "Goods over 3.5t. and under 7.5t", 19 "Van / Goods 3.5 tonnes mgw
or under" or 9 "Car". The other party is either the pedestrian casualties of a
single-vehicle collision (`casualty_class` 3) or, in a two-vehicle collision with no
pedestrian casualty, the other vehicle by `vehicle_type` (pedal cycle 1; motorcycle 2–5, 23,
97; car or taxi 8, 9). Casualties counted are the other party's; fatal is
`casualty_severity` 1.

| Turning vehicle | Collisions | Car or taxi | Pedal cycle | Pedestrian | Motorcycle | Rest |
|---|---:|---:|---:|---:|---:|---:|
| Goods 7.5 t and over | 274 | 91 | 78 | 54 | 24 | 27 |
| Goods 3.5–7.5 t | 95 | 23 | 37 | 18 | 10 | 7 |
| Van | 2,022 | 428 | 805 | 323 | 284 | 182 |
| Car | 18,206 | 6,342 | 5,502 | 2,753 | 1,994 | 1,615 |

Fatal casualties of the other party, goods 7.5 t and over: pedestrians 11 of 59, cyclists 13
of 78, motorcyclists 2 of 24, car occupants 0 of 98. Car turning left: pedestrians 20 of
2,853, cyclists 2 of 5,504.

Computed here (Woolf intervals; Mantel–Haenszel across urban or rural by speed limit 20–30
against 40–70): odds that the other party of a left-turning goods vehicle of 7.5 t and over
is a pedestrian, against a left-turning car, 1.38 (1.02–1.86), adjusted 1.65 (1.21–2.25);
a cyclist 0.92 (0.71–1.20), adjusted 1.06 (0.81–1.40). Goods 3.5–7.5 t: pedestrian 1.33
(0.79–2.25), cyclist 1.48 (0.97–2.26), adjusted. Van: pedestrian 1.04 (0.91–1.18), cyclist
1.51 (1.37–1.66), adjusted.

## Defects noticed

- **No exposure.** Nothing counts how often vehicles move off from rest, where, or with
  people in front. These are shares of casualties, not risks.
- **Moving off is not defined.** The guide gives the label only. Whether it covers moving
  off from a queue, a stop line, a kerbside stop or a parked position, and whether the
  vehicle was turning, is not recorded.
- **Front impact is the vehicle's, not the body's.** `first_point_of_impact` says which part
  of the vehicle struck first, not whether the pedestrian was knocked clear or run over.
- **One vehicle per casualty.** As in the
  [vehicle-type extract](dft-stats19-2021-2025-pedestrians-by-vehicle-type.md), a pedestrian
  is counted against the one vehicle named on the casualty row.
- **Severity recording changed.** Only fatal and total counts are used, which the change to
  injury-based severity reporting does not alter.
- **Small numbers.** The 25 deaths behind goods vehicles moving off are five years of a
  whole country; a few cases either way move the shares.
