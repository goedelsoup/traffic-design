---
name: "City of Melbourne — Pedestrian Counting System (counts per hour), every sensor, August–October 2025 and August–1 October 2026, read for the AFL Grand Final days"
description: "Hourly counts at every sensor in the dataset for August to October 2025 and August to 1 October 2026; each sensor's arrival (10:00–13:00) and departure (17:00–19:00) counts on the two Grand Final Saturdays against the median of other Saturdays, to see which counted paths carried the stadium crowd."
type: dataset
obtained: true
retrieved: 2026-10-03
ttl_days: 365
location:
  - kind: url
    value: "https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-monthly-counts-per-hour/exports/csv?select=location_id,sensing_date,hourday,direction_1,direction_2,pedestriancount&where=sensing_date>=date'2025-08-01' and sensing_date<date'2025-11-01' or sensing_date>=date'2026-08-01' and sensing_date<date'2026-10-02'"
    description: CSV export as downloaded (query parameters URL-encoded in the request); 349,491 rows, 102 locations, 1 August 2025 to 1 October 2026
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-sensor-locations/
    description: sensor locations dataset, exported as CSV and used to name locations and their directions
---

City of Melbourne, *Pedestrian Counting System (counts per hour)*, open dataset published
on data.melbourne.vic.gov.au. This is a fourth extract of the dataset; the
[Birrarung Marr extract](melbourne-pedestrian-counting-system-birrarung-marr-grand-final.md)
read one sensor, location 161, on the same two days. Event dates are from the
[AFL match reports](afl-2025-2026-grand-final-match-reports.md).

## What was read

Every row's `location_id`, `sensing_date`, `hourday`, `direction_1` and `direction_2`, with
sensor names, directions and coordinates from the locations dataset. Hours with no row count
as zero. For each sensor, the reader summed both directions over hours 10, 11 and 12
(arrival) and 17 and 18 (departure) on Saturday 27 September 2025 and Saturday 26 September
2026, and took the median of the same windows over every other Saturday of the same year in
the extract that had all those hours: 12 Saturdays in 2025, 7 or 8 in 2026. Excess is the
Grand Final count less that median. 100 sensors qualified in 2025 and 97 in 2026.

**Location 136.** "COM Pole 1120 - Towards the City, Near Federation Square Bridge",
installed 2023-11-03, `direction_1` East and `direction_2` West, latitude −37.8184141,
longitude 144.97357915. That is about 200 m east of location 161 (longitude 144.97131336)
along the same riverside reach. Hourly counts, East / West:

| Hour | 2025 East | 2025 West | 2026 East | 2026 West |
|---|---:|---:|---:|---:|
| 09:00 | 1,017 | 132 | 707 | 138 |
| 10:00 | 2,391 | 145 | 1,827 | 223 |
| 11:00 | 5,748 | 70 | 5,396 | 247 |
| 12:00 | 7,643 | 71 | 6,170 | 47 |
| 13:00 | 1,870 | 112 | 1,002 | 135 |
| 16:00 | 107 | 145 | 116 | 154 |
| 17:00 | 80 | 5,967 | 100 | 5,867 |
| 18:00 | 21 | 6,101 | 89 | 7,669 |
| 19:00 | 19 | 368 | 59 | 300 |

Day totals: 2025, East 20,111 and West 14,145; 2026, East 16,300 and West 16,042. The 2026
day has rows for 22 hours.

## Weekday commuter direction check

A later reading took, from the same extract, every Monday–Friday hour starting 08:00 and
17:00, summed over the 110 weekdays held (66 at location 108), at sensors next to a railway
station or on the walk between one and the office grid. The predicted morning direction is
the reader's: away from the named station. Counts are `direction_1` / `direction_2`, with
the share in `direction_1`; directions are as the locations dataset lists them.

| Location | Listed 1 / 2 | Predicted at 08:00 (from) | 08:00 | 17:00 |
|---|---|---|---|---|
| 58 Bourke St - Spencer St (North) | East / West | East (Southern Cross) | 162,540 / 19,021 (90%) | 85,063 / 123,947 (41%) |
| 24 Spencer St-Collins St (North) | East / West | East (Southern Cross) | 173,665 / 112,136 (61%) | 129,211 / 206,360 (39%) |
| 23 Spencer St-Collins St (South) | East / West | East (Southern Cross) | 88,148 / 39,414 (69%) | 35,922 / 80,435 (31%) |
| 9 Southern Cross Station | East / West | West, to Docklands (Southern Cross) | 12,211 / 290,422 (4%) | 241,565 / 18,092 (93%) |
| 72 Flinders St- ACMI | East / West | East (Flinders Street) | 55,060 / 10,114 (84%) | 21,201 / 75,080 (22%) |
| 84 Elizabeth St - Flinders St (East) | North / South | North (Flinders Street) | 140,043 / 38,886 (78%) | 112,905 / 208,325 (35%) |
| 41 Flinders La-Swanston St (West) | North / South | North (Flinders Street) | 156,134 / 48,262 (76%) | 162,170 / 214,375 (43%) |
| 5 Princes Bridge | North / South | South (Flinders Street) | 39,623 / 83,631 (32%) | 144,856 / 126,811 (53%) |
| 14 Sandridge Bridge | North / South | South (Flinders Street) | 29,201 / 61,128 (32%) | 94,883 / 21,780 (81%) |
| 47 Melbourne Central-Elizabeth St (East) | North / South | South (Melbourne Central) | 27,048 / 66,148 (29%) | 140,172 / 99,882 (58%) |
| 107 Royal Mint 280 William St | North / South | South (Flagstaff) | 7,952 / 25,936 (23%) | 23,455 / 16,641 (58%) |
| 108 William St - Little Lonsdale St (West) | North / South | South (Flagstaff) | 13,646 / 135,575 (9%) | 96,193 / 16,557 (85%) |

At all twelve the 08:00 majority is in the predicted direction, and the 17:00 share moves
the other way. Locations 18 "Collins Place (North)" and 17 "Collins Place (South)", both
listed East / West and about 20 m apart, run opposite ways: North 7% at 08:00 and 88% at
17:00, South 86% and 30%. That spot lies between Parliament and Flinders Street stations,
so the reader made no prediction there.

## Weekday hours across the spring clock change

A later reading took weekday hourly totals, both directions summed, across the start of
daylight saving in Victoria on Sunday 5 October 2025 (the date is the reader's, not from a
source held). Only complete days (all 24 hours) were used, and Friday 26 September 2025, a
public holiday, was dropped. Each comparison uses the sensors complete on every weekday of
both its windows. Windows: before, in term, 1–19 September (15 weekdays); before, in school
holidays, 22 September–3 October (9); after, 6–24 October (15); after, later, 13–31 October
(15). The school-holiday dates are the reader's.

Controls are 12:00–16:59, light in both windows, and 21:00–23:59, dark in both. By the
reader's reckoning of sunset (about 18:15–18:25 standard time in late September, 19:25–19:50
daylight time in October; no source held), the 19:00 hour went from dark to light at the
change and 18:00 from dusk to light. Ratios are after over before.

| Comparison | Sensors | Light controls | Dark controls | 18:00 rel. light / dark | 19:00 rel. light / dark |
|---|---:|---:|---:|---|---|
| Term before, after | 39 | 1.069 | 1.196 | 1.050 / 0.939 | 1.086 / 0.971 |
| Holidays before, after | 44 | 0.947 | 1.114 | 1.122 / 0.954 | 1.143 / 0.971 |
| Term before, later after | 38 | 1.019 | 1.167 | 1.030 / 0.899 | 1.078 / 0.941 |

Bootstrap over days, 2,000 draws, 95% ranges for 19:00: term before and after, 0.963–1.209
relative to light and 0.849–1.124 relative to dark; holidays before, 1.008–1.293 and
0.845–1.129; later after, 0.948–1.206 and 0.791–1.110. For 18:00, term before and after,
0.988–1.118 and 0.785–1.130. Per sensor, 19:00 relative to light, term before and after:
median 1.061, tenth to ninetieth percentile 0.985–1.193, above 1 at 34 of 39 sensors with
at least 50 an hour before.

## Hour against the peak hour, every sensor

A later reading repeated, for every sensor, the hour-against-peak method of the
[2025 extract](melbourne-pedestrian-counting-system-2025.md): Monday–Friday of August–October
2025, complete days only, both directions summed. Each sensor's peak hour is the highest hour
of its mean weekday profile, and each hour is given as a share of that peak. Sensors needed
at least 30 complete weekdays and a mean of at least 2,000 a day: 63 qualified.

Peak hour: 08:00 at 6 sensors, 12:00 at 12, 13:00 at 10, 17:00 at 29, 18:00 at 4, 19:00 and
20:00 at one each.

| Hour, share of peak | Median | 10th–90th percentile | Minimum | Within 10% | Within 20% |
|---|---:|---|---:|---:|---:|
| 17:00 | 0.996 | 0.750–1.000 | 0.595 | 40 of 63 | 52 of 63 |
| 17:00, median of daily shares | 0.951 | 0.739–1.000 | 0.573 | 40 of 63 | 50 of 63 |
| 12:00 | 0.862 | 0.600–1.000 | 0.142 | 27 of 63 | 34 of 63 |
| 08:00 | 0.536 | 0.233–0.888 | 0.097 | 6 of 63 | 8 of 63 |

17:00 against the peak, by when the sensor peaks: 07:00–09:00, 6 sensors, median 0.861
(0.662–0.956), 2 within 10%; 11:00–14:00, 22 sensors, median 0.834 (0.595–1.000), 6 within
10%; 15:00–18:00, 33 sensors, median 1.000 (0.875–1.000), 32 within 10%; later, 2 sensors,
0.749 and 0.801. Lowest: 162 "iHub 489 Elizabeth Street" 0.60, 40 "Lonsdale St-Spring St
(West)" 0.61, 49 "QVM-Therry St (South)" 0.64, 17 "Collins Place (South)" 0.66. As a check,
location 1, the Bourke Street Mall sensor, comes out at 0.939 (0.92 in the 2025 extract over
the whole year) and location 9, Southern Cross Station, at 0.844 (0.88 there).

## Monday and Friday at the commuter sensors

A later reading took the twelve sensors of the commuter direction check over August–October
2025, complete days only, both directions summed, with Friday 26 September, a public
holiday, removed. For each sensor the Monday mean and the Friday mean are given against the
mean of Tuesday to Thursday: the whole day, the hour from 08:00 and the hour from 17:00.
Each sensor had 12 or 13 Mondays and Fridays and 33–39 midweek days, except location 14
(9, 7 and 25).

| Location | Fri day | Fri 08:00 | Fri 17:00 | Mon day | Mon 08:00 | Mon 17:00 |
|---|---:|---:|---:|---:|---:|---:|
| 58 Bourke St - Spencer St (North) | 1.00 | 0.72 | 0.85 | 0.87 | 0.83 | 0.87 |
| 24 Spencer St-Collins St (North) | 0.91 | 0.70 | 0.75 | 0.87 | 0.84 | 0.86 |
| 23 Spencer St-Collins St (South) | 0.82 | 0.63 | 0.66 | 0.77 | 0.76 | 0.78 |
| 9 Southern Cross Station | 0.65 | 0.55 | 0.47 | 0.79 | 0.73 | 0.87 |
| 72 Flinders St- ACMI | 1.09 | 0.67 | 0.81 | 0.80 | 0.75 | 0.87 |
| 84 Elizabeth St - Flinders St (East) | 1.05 | 0.78 | 0.93 | 0.92 | 0.85 | 0.92 |
| 41 Flinders La-Swanston St (West) | 1.17 | 0.87 | 1.07 | 0.89 | 0.93 | 0.90 |
| 5 Princes Bridge | 1.20 | 0.73 | 1.01 | 0.93 | 0.88 | 0.89 |
| 14 Sandridge Bridge | 0.90 | 0.62 | 0.73 | 0.84 | 0.77 | 0.87 |
| 47 Melbourne Central-Elizabeth St (East) | 1.10 | 0.76 | 0.96 | 0.91 | 0.79 | 0.91 |
| 107 Royal Mint 280 William St | 1.04 | 0.85 | 1.03 | 0.92 | 0.93 | 0.89 |
| 108 William St - Little Lonsdale St (West) | 0.81 | 0.73 | 0.66 | 0.88 | 0.87 | 0.96 |
| Median | 1.02 | 0.73 | 0.83 | 0.88 | 0.83 | 0.88 |

School-term weeks only, the medians were 1.02, 0.72, 0.82, 0.87, 0.85 and 0.88, and the
Friday 08:00 range 0.54–0.87.

## Sunday against the other days, every sensor

A later reading took August–October 2025, complete days only, both directions summed, with
Friday 26 September (public holiday) and Saturday 27 September (Grand Final) removed. Sensors
needed at least 8 complete days of each weekday and a mean of at least 2,000 a day: 59
qualified. For each, the Sunday mean daily total is set against the mean of the Monday to
Saturday means.

Sunday against Monday–Saturday: median −11.7%, tenth to ninetieth percentile −52.3% to
+12.0%, range −86.7% to +31.4%. 17 sensors were 26% or more below, 20 within ±10%, 15 above
zero. Saturday against Monday–Friday: median +17.7%, above zero at 43 of 59.

Deepest Sunday dips: 9 "Southern Cross Station" −87%, 108 "William St - Little Lonsdale St
(West)" −71%, 17 "Collins Place (South)" −66%, 42 "Grattan St-Swanston St (West)" −60%, 6
"Flinders Underpass - Myki Barriers" −53%. Highest Sundays: 29 "St Kilda Rd-Alexandra
Gardens" +31%, 31 "Lygon St (West)" +23%, 27 "QV Market-Peel St" +20%.

A retail signature, by the reader's rule: weekday peak hour 11:00–14:00 and Saturday above
the Monday–Friday mean. 16 sensors met it. Their Sunday change: median −7.7%, range −27.2% to
+19.8%; 2 at 26% or more below, 67 "Flinders Ln -Degraves St (South)" and 53 "Collins Street
(North)", both −27%. Locations 1 and 2, Bourke Street Mall North and South, −8% each.

## Arrival and departure excess, largest

| Location | 2025 arrival: GF / median / excess | 2025 departure excess | 2026 arrival: GF / median / excess | 2026 departure excess |
|---|---|---:|---|---:|
| 161 Birrarung Marr - COM - Pole 1109 | 17,894 / 956 / 16,938 | 11,262 | 12,587 / 1,044 / 11,544 | 11,559 |
| 136 COM Pole 1120 | 16,068 / 578 / 15,490 | 11,771 | 13,910 / 508 / 13,402 | 13,420 |
| 35 Southbank Promenade | 9,809 / 5,886 / 3,922 | 3,373 | 4,487 / 5,687 / −1,200 | 1,766 |
| 5 Princes Bridge | 8,053 / 5,782 / 2,271 | 2,262 | — | — |
| 142 Hamer Hall Entrance | 4,780 / 2,712 / 2,068 | 2,139 | — | — |
| 72 Flinders St- ACMI | 3,181 / 1,350 / 1,830 | 1,142 | 2,733 / 1,077 / 1,656 | 1,936 |
| 14 Sandridge Bridge | 2,966 / 1,383 / 1,583 | 643 | 1,734 / 1,348 / 386 | 274 |
| 117 114 Flinders Street Car Park Footpath | 2,338 / 822 / 1,516 | 964 | 1,770 / 828 / 942 | 2,026 |
| 79 Flinders St (South) | 4,045 / 2,682 / 1,362 | 776 | 4,229 / 2,468 / 1,761 | 1,336 |
| 41 Flinders La-Swanston St (West) | 9,704 / 8,470 / 1,234 | −152 | 9,581 / 7,059 / 2,522 | 469 |
| 123 Birrarung Marr East - Batman Ave Bridge Entry | 630 / 200 / 430 | 294 | 630 / 190 / 440 | 162 |

A dash: the sensor was not among the 15 largest that year and its row was not kept.

Excluding 136 and 161, the positive excesses summed to 22,768 at arrival and 14,734 at
departure in 2025, and 9,069 and 11,363 in 2026. Sensors other than 136 and 161 with an
arrival excess over 1,000: 8 in 2025, 3 in 2026.

## Defects noticed

- **Direction check is behavioural.** The commuter check shows that listed directions fit
  predicted flows; it is not a statement by the publisher, and station positions and
  predictions are the reader's.

- **Excess is not crowd.** A sensor's excess may count the same people as another's, on a
  walk past several sensors; and ordinary Saturday traffic varies, so small excesses may be
  noise. The summed excesses are not a count of distinct people.
- **Clock-change controls drift.** Late-evening counts rose about a fifth into October in
  every comparison, and the light controls moved by −5% to +7% depending on whether the
  before window held school holidays. The two controls bracket the switch hour rather than
  pin it.
- **Peak-hour classes are the reader's.** Sensors are grouped by the hour they peak, not by
  land use, and the spring weeks include school holidays.
- **The median base is small.** 7 to 12 Saturdays per year, some with their own events.
- **No coverage of the ground's other approaches.** The sensors are in the central city and
  Southbank; the dataset has none at Richmond, Jolimont or the stations, so walks from them
  are not counted.
- **Direction headings.** As in the Birrarung Marr extract, `direction_1` and `direction_2`
  are matched to East and West by order.
- **Location 136's name.** "Towards the City" names the sensor, not the direction of either
  count.
