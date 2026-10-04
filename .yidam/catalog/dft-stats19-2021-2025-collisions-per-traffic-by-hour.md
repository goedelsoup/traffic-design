---
name: "Department for Transport — STATS19 collisions 2021–2025 by hour of the week, set against TRA0307 traffic indices"
description: "Police-recorded personal injury collisions in Great Britain, 2021–2025, counted by year, day of week and hour, divided among hours in proportion to each year's TRA0307 traffic index to give collisions per unit of motor traffic relative to the average hour; with crash-involved car drivers' distance from home and journey purpose by month and road type; a derived tally."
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
    description: vehicle file, last 5 years, read for the driver and vehicle mix
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-last-5-years.csv
    description: casualty file, last 5 years, read for pedestrian casualties
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a0b7e78c510c3913d8267ce/tra0307-traffic-distribution-by-time-of-day.ods
    description: TRA0307 traffic indices, as read
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a0b7ea0fcae986635db9142/tra0308-traffic-distribution-by-time-of-day-and-selected-vehicle-type.ods
    description: TRA0308 traffic indices by vehicle type, 2021–2025 "Cars and Taxis" rows, read for the car-only comparison
---

A derived tally joining the [STATS19 collision file](dft-stats19-2021-2025-crossing-type-darkness.md)
to [TRA0307](dft-tra0307-traffic-by-time-of-day.md). Counts and ratios are by this catalog's
own arithmetic.

**Method.** Each collision is placed by `collision_year`, `day_of_week` (1 "Sunday" to 7
"Saturday") and the hour of `time`. For each year, the year's collisions are shared out over
the 168 hours of the week in proportion to that year's TRA0307 index; that is the expected
count if every unit of motor traffic carried the same risk. The ratio is observed over
expected, summed over 2021–2025. A ratio of 1 is the average.

| 2021–2025 | Collisions | Expected | Ratio | Killed or serious | Fatal | One vehicle | Share of 2025 traffic |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sat and Sun, 00:00–05:00 | 12,166 | 3,818 | 3.19 | 31.2% | 3.44% | 50.5% | 0.76% |
| Mon–Fri, 00:00–05:00 | 12,222 | 7,306 | 1.67 | 30.2% | 3.52% | 47.7% | 1.47% |
| Mon–Fri, 05:00–07:00 | 11,457 | 19,826 | 0.58 | 27.0% | 2.31% | 27.7% | 3.92% |
| Mon–Fri, 07:00–09:00 and 16:00–18:00 | 117,940 | 117,369 | 1.00 | 21.7% | 0.92% | 26.0% | 22.74% |
| All hours | 513,801 | 513,801 | 1.00 | 24.2% | 1.47% | 29.3% | 100% |

The highest single hour was Sunday 02:00–03:00, ratio 3.89; the lowest Tuesday 06:00–07:00,
0.55. Saturday ratios for 01:00, 02:00 and 03:00 were 3.61, 3.57 and 3.03; Sunday's 3.56, 3.89
and 3.80.

## Who was involved, small hours

A later reading joined the vehicle and casualty files by `collision_index`. Drivers are the
motor vehicles in each group; pedal cycles and vehicle types −1 and 99 are left out. Shares
are of drivers with the field known. `journey_purpose_of_driver` (1 "Journey as part of work",
2 "Commuting to or from work", 9 "Personal business or leisure"; 6 "Not known or not
requested" left out) and `driver_distance_banding` (1 "Collision occurred within 5km of
drivers home postcode") are newer fields, so they are known for a minority.

| 2021–2025 | Sat and Sun 00:00–05:00 | Mon–Fri 00:00–05:00 | Mon–Fri peaks | All hours |
|---|---:|---:|---:|---:|
| Motor vehicles | 19,104 | 19,357 | 196,444 | 852,506 |
| Driver aged 17–24 | 4,155 / 14,547 (28.6%) | 4,082 / 14,988 (27.2%) | 14.5% | 16.1% |
| Driver aged 65+ | 2.5% | 2.9% | 8.5% | 10.5% |
| Driver male | 12,412 / 14,890 (83.4%) | 12,873 / 15,306 (84.1%) | 65.8% | 69.6% |
| Within 5 km of home | 2,249 / 4,886 (46.0%) | 2,272 / 5,186 (43.8%) | 50.9% | 49.7% |
| Commuting | 872 / 5,222 (16.7%) | 1,381 / 6,132 (22.5%) | 42.4% | 28.8% |
| Personal business or leisure | 1,402 / 5,222 (26.8%) | 1,289 / 6,132 (21.0%) | 14.7% | 24.6% |
| Left the carriageway | 4,371 (22.9%) | 4,675 (24.2%) | 8.1% | 10.9% |
| Taxi or private hire car (`vehicle_type` 8) | 1,142 / 19,853 (5.8%) | 645 / 20,309 (3.2%) | — | 1.6% |

By collision, with a pedestrian casualty (`casualty_class` 3), with a pedal cycle, and with
neither:

| 2021–2025 | Collisions | Pedestrian | Pedal cycle | Motor only |
|---|---:|---:|---:|---:|
| Sat and Sun 00:00–05:00 | 12,166 | 2,058 (16.9%) | 679 (5.6%) | 9,454 (77.7%) |
| Mon–Fri 00:00–05:00 | 12,222 | 1,386 (11.3%) | 891 (7.3%) | 9,959 (81.5%) |
| All hours | 513,801 | 90,723 (17.7%) | 79,812 (15.5%) | 346,081 (67.4%) |

Against the expected counts in the first table, motor-only collisions give 9,454 / 3,818 =
2.48 at weekends and 9,959 / 7,306 = 1.36 on weekday nights; pedestrian collisions 0.54 and
0.19. These reuse the all-collision expectation, so they compare the two nights; they are
not ratios to the average hour by type.

## Motor-only collisions, small hours, by kind

A further reading (2026-10-03) took the motor-only collisions above (no pedestrian casualty
and no pedal cycle, `vehicle_type` 1) at 00:00–04:59 and described each from the collision
file (`number_of_vehicles`, `urban_or_rural_area`, `speed_limit`, `first_road_class`,
`light_conditions` 4 "Darkness - lights lit", `road_surface_conditions` 2 "Wet or damp",
`collision_severity`), the vehicle file (any vehicle with `vehicle_leaving_carriageway` other
than 0, 9 or −1; `skidding_and_overturning` 1 or 2; `vehicle_type` 8 taxi, 2–5 and 97
motorcycle, 19–21 and 98 goods; `age_band_of_driver` 4 "16 - 20") and the casualty file
(`casualty_class` 2 "Passenger"; two or more casualties). The last column divides each
count by the expected counts of the first table, 3,818 and 7,306.

| Motor-only, 00:00–04:59 | Sat and Sun | Mon–Fri | Over expected, Sat and Sun / Mon–Fri |
|---|---:|---:|---:|
| Collisions | 9,454 | 9,959 | 2.48 / 1.36 |
| One vehicle | 4,159 (44.0%) | 4,484 (45.0%) | 1.09 / 0.61 |
| A vehicle left the carriageway | 4,045 (42.8%) | 4,383 (44.0%) | 1.06 / 0.60 |
| A vehicle skidded | 2,203 (23.3%) | 2,566 (25.8%) | 0.58 / 0.35 |
| Killed or serious | 2,679 (28.3%) | 2,811 (28.2%) | 0.70 / 0.38 |
| Fatal | 288 (3.0%) | 297 (3.0%) | |
| A driver aged 16–20 | 1,892 (20.0%) | 1,985 (19.9%) | |
| A passenger hurt | 3,473 (36.7%) | 3,133 (31.5%) | 0.91 / 0.43 |
| Two or more casualties | 2,663 (28.2%) | 2,472 (24.8%) | |
| Urban | 5,875 (62.1%) | 5,807 (58.3%) | 1.54 / 0.79 |
| Speed limit 50–70 mph | 2,634 (27.9%) | 3,187 (32.0%) | |
| Motorway or A(M) | 450 (4.8%) | 659 (6.6%) | |
| Darkness, lights lit | 6,135 (64.9%) | 6,060 (60.8%) | |
| Wet or damp | 2,878 (30.4%) | 3,271 (32.8%) | |
| A taxi | 727 (7.7%) | 421 (4.2%) | |
| A motorcycle | 986 (10.4%) | 1,320 (13.3%) | |
| A goods vehicle | 883 (9.3%) | 1,383 (13.9%) | 0.23 / 0.19 |

## Car drivers by month

A further reading took car drivers (`vehicle_type` 9 "Car") in every collision, by the month
of the collision's `date`, on motorways (`first_road_class` 1 "Motorway") and on rural roads
(`urban_or_rural_area` 2) other than motorways. `driver_distance_banding` is filled only for
2024 and 2025 (codes 1–5); for 2021–2023 every row is −1. Bands 4 "between 20.001 and 100km"
and 5 "over 100km of drivers home postcode". Purpose shares are of codes 1, 2, 7, 8 and 9,
leaving out 6 "Not known or not requested".

| Car drivers | August | Other months |
|---|---:|---:|
| Motorway, over 100 km from home (2024–2025) | 126 / 776 (16.2%) | 1,103 / 7,797 (14.1%) |
| Motorway, over 20 km from home (2024–2025) | 60.8% | 56.7% |
| Motorway, personal business or leisure (2021–2025) | 305 / 743 (41.0%) | 2,745 / 7,841 (35.0%) |
| Rural non-motorway, over 100 km from home (2024–2025) | 534 / 6,358 (8.4%) | 3,417 / 64,848 (5.3%) |
| Rural non-motorway, over 20 km from home (2024–2025) | 30.6% | 23.9% |

By month, the motorway leisure share ran from 30.4% in January to 41.0% in August, the
highest; October was 37.0%. Motorway drivers over 100 km from home ranged from 11.8% (March)
to 16.6% (May); October 15.7%. On rural non-motorway roads the share over 100 km from home
rose from 3.6% in January to 8.4% in August, the highest, and 5.9% in September.

## Car-only collisions against car traffic, small hours

A later reading (2026-10-03) took collisions with no pedestrian casualty, no pedal cycle, and
every vehicle `vehicle_type` 8 "Taxi/Private hire car" or 9 "Car": 196,951 in 2021–2025. Their
expected counts were computed as in the first table, once with the TRA0307 all-motor-vehicle
index and once with the 2021–2025 "Cars and Taxis" rows of
[TRA0308](dft-tra0307-tra0308-traffic-by-hour-and-day.md).

| Car-only, 00:00–04:59 | Collisions | Expected, all-vehicle index | Ratio | Expected, cars-and-taxis index | Ratio |
|---|---:|---:|---:|---:|---:|
| Sat and Sun | 7,265 | 1,463 | 4.97 | 1,424 | 5.10 |
| Mon–Fri | 6,966 | 2,800 | 2.49 | 2,276 | 3.06 |
| Sat and Sun over Mon–Fri | | | 2.00 | | 1.67 |

The cars-and-taxis index gives weekday nights a smaller share of traffic than the
all-vehicle index does, so the weekday ratio rises and the weekend-over-weekday ratio falls
from 2.00 to 1.67, about a quarter of its logarithm. On the observed counts alone (Poisson),
the 1.67 has an interval of about 1.62–1.72; the index carries no stated error. Reader's
arithmetic.

## Defects noticed

- **Different populations.** The traffic index counts motor vehicles; the collisions include
  pedestrians and cyclists, whose own hourly pattern is not in the index.
- **Flow, not distance.** The index measures flow past counting points, not vehicle-kilometres
  or time on the road.
- **Pandemic years.** TRA0307 flags 2020–2021 as affected; 2021 is included.
- **Crash-involved drivers, not drivers on the road.** The driver mix is of vehicles in
  collisions. Without the mix of drivers in traffic, it cannot give each group's risk.
- **All motor traffic is one index.** TRA0307 does not split the hourly index by vehicle
  type, so a weekday night with more goods vehicles in its traffic cannot be told from one
  with safer traffic.
- **Day boundary.** Both sources use calendar days, so Saturday 01:00 is the night of Friday.
