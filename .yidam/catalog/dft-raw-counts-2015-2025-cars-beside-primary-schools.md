---
name: "Department for Transport — road traffic raw manual counts, England 2015–2019 and 2022–2025, car flow at 15:00 against 17:00 beside primary schools, with OpenStreetMap school locations"
description: "Hourly car and taxi counts from DfT manual count points in England, 07:00–19:00 on weekdays in term time, at points within 150 m of a primary school against points with no school within 750 m and against points 300–750 m from one at equal school density; whether a road beside a school carries more cars at 15:00 than at 17:00, set before running."
type: dataset
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: url
    value: "https://storage.googleapis.com/dft-statistics/road-traffic/downloads/data-gov-uk/dft_traffic_counts_raw_counts.zip"
    description: "DfT raw manual counts for Great Britain, one row per count point, direction, date and hour, dated June 2026 inside the archive (sha256 8b5ff900…)"
  - kind: url
    value: "https://overpass-api.de/api/interpreter?data=%5Bout%3Ajson%5D%5Btimeout%3A300%5D%3Barea%5B%22ISO3166-2%22%3D%22GB-ENG%22%5D-%3E.e%3Bnwr%5B%22amenity%22%3D%22school%22%5D%28area.e%29%3Bout%20center%20tags%3B"
    description: "OpenStreetMap schools in England through the Overpass API, 25,535 features at OSM base 2026-10-21T20:12Z, © OpenStreetMap contributors, ODbL (sha256 e7ccacb1…)"
---

Department for Transport, *road traffic raw counts*, read with OpenStreetMap school locations.
At network level the 15:00 car hour carries about 0.9 of the 17:00 hour, and term time barely
moves it ([TRA0305d](dft-tra0305-traffic-by-month.md)). This reading asks whether a road
right beside a primary school still peaks at 15:00. The groups, measure and test were written
before any count was read. The Department for Education's register of schools was tried first,
and its download returned a server error.

## What was read

- **Counts.** DfT manual counts in England, 2015–2019 and 2022–2025. Cars and taxis are summed
  over both directions for each count point and date. Only counts holding all twelve hours from
  07:00 to 18:00 are kept. There are 64,226 counts at 25,443 points.
- **Schools.** OpenStreetMap features tagged `amenity=school`, taken at their centre. A school is
  primary if it is tagged `school=primary`, or `isced:level` 1 or 0;1, or its name holds
  "primary", "infant" or "junior". 16,473 carry `school=primary`.
- **Groups.** NEAR is a count point within 150 m of a primary school's centre. FAR is a point
  with no school of any kind within 750 m. Others are left out. Each is split by DfT road type,
  Major or Minor.
- **Count dates.** All are Monday to Friday, March to early November with none in August. In
  every year they stop before the late-May half-term week and before about 20 July.

## Set before running

- **Primary.** On Minor roads, the ratio of mean cars in the 15:00–16:00 hour to mean cars in
  the 17:00–18:00 hour, NEAR against FAR. The 95% interval is by bootstrap over count points,
  with 1,000 draws.
- **Checks.** The same on Major roads. The 14:00 and 08:00 hours against 17:00. The share of
  NEAR counts whose 15:00 hour exceeds their 17:00 hour. The Whitsun half-term week against
  other May and June dates.
- **Reading rule.** A NEAR/FAR interval above 1 means the school shows at 15:00. A NEAR ratio
  above 1 means those roads peak at 15:00 rather than 17:00.
- **Expectation.** Minor NEAR 1.0–1.2 and FAR about 0.85, so NEAR/FAR 1.15–1.4. Major NEAR/FAR
  1.0–1.1. In half-term, NEAR falls to FAR's level.

## Primary result

| Minor roads, cars 15:00 ÷ 17:00 | Ratio | 95% interval | Points | Counts |
|---|---:|---:|---:|---:|
| NEAR, within 150 m of a primary school | 0.971 | 0.953–0.990 | 934 | 2,897 |
| FAR, no school within 750 m | 0.773 | 0.764–0.784 | 4,022 | 11,870 |
| **NEAR ÷ FAR** | **1.255** | **1.229–1.284** | | |

By the rule set before running, the school shows at 15:00. The contrast falls inside the
expected range. Beside a primary school the 15:00 hour still carried a little less than the
17:00 hour, below the expected 1.0–1.2.

| Check | NEAR | FAR | NEAR ÷ FAR |
|---|---:|---:|---:|
| Major, 15:00 ÷ 17:00 | 0.862 (528 points) | 0.788 (4,454 points) | 1.095 (1.079–1.113) |
| Minor, 14:00 ÷ 17:00 | 0.738 | 0.647 | 1.142 (1.109–1.169) |
| Minor, 08:00 ÷ 17:00 | 1.054 | 0.927 | 1.138 (1.105–1.169) |
| Major, 14:00 ÷ 17:00 | 0.789 | 0.709 | 1.114 (1.094–1.138) |
| Major, 08:00 ÷ 17:00 | 0.883 | 0.840 | 1.051 (1.026–1.076) |
| Minor, share of counts with 15:00 above 17:00 | 54.5% | 26.5% | |
| Major, share of counts with 15:00 above 17:00 | 14.3% | 6.3% | |

The busiest hour of a NEAR count on a Minor road was 08:00 in 1,242 of 2,897 counts, 17:00 in
612 and 15:00 in 574. On a Major road it was 17:00 in 394 of 868 and 15:00 in 37. The half-term
check could not be run, because no count falls in that week.

## Checks after the primary result

Added after the primary result. They were not set before running.

**Distance to the nearest primary school**, Minor roads, cars 15:00 ÷ 17:00:

| Nearest primary school | Ratio | Points |
|---|---:|---:|
| 0–75 m | 0.967 | 185 |
| 75–150 m | 0.972 | 749 |
| 150–300 m | 0.929 | 2,230 |
| 300–750 m | 0.886 | 5,303 |
| No school within 750 m | 0.773 | 4,022 |

**Equal school density.** FAR points are mostly away from towns, so NEAR is also set against
points 300–750 m from a primary school, within the same count of schools within 2 km. 400
draws.

| Schools within 2 km | Road | NEAR | 300–750 m | NEAR ÷ 300–750 m |
|---|---|---:|---:|---:|
| 1–4 | Minor | 1.011 (343 points) | 0.847 | 1.194 (1.128–1.278) |
| 5–9 | Minor | 0.926 (116 points) | 0.864 | 1.071 (1.015–1.132) |
| 10 or more | Minor | 0.970 (475 points) | 0.902 | 1.076 (1.055–1.100) |
| 1–4 | Major | 0.807 (45 points) | 0.795 | 1.016 (0.954–1.088) |
| 5–9 | Major | 0.838 (61 points) | 0.796 | 1.053 (0.987–1.104) |
| 10 or more | Major | 0.872 (422 points) | 0.823 | 1.059 (1.046–1.075) |

At equal school density the school's lift at 15:00 is about 7–19% on Minor roads and about
2–6% on Major roads. That is smaller than the primary contrast, part of which is town against
country.

## Defects noticed

- **The school is a point.** An OpenStreetMap school's centre is not its gate, and a count point
  within 150 m may be on a road the school does not open onto.
- **No closing times.** Neither source gives a school's day, so a clock hour may split the
  pick-up, and it does not hold the peak quarter hour.
- **Term days only.** No count falls in a school holiday, so there is no within-site holiday
  contrast.
- **Manual counts on single days.** Each count is one day at one point. The 54.5% share of
  single counts is noisier than the ratio of means.
- **OpenStreetMap tagging is incomplete.** Untagged or mistagged primaries add NEAR points to
  the other groups and dilute the contrast.
