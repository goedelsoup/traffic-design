---
name: "National Highways — WebTRIS traffic flow data, 15-minute reports at 140 trunk-road and motorway sites in Devon and Cornwall, 2022–2025, August peak hour against the weekday commuter peak hour"
description: "The city-ring test of the August peak hour repeated on the holiday routes into the South West peninsula — the A30, M5, A38, A35 and A303 west of 3° W and south of 51.1° N; whether a holiday route's August peak hour beats its commuter peak, set before running, with cars, day of week, Saturdays, roads and the city-ring sites as checks."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://webtris.nationalhighways.co.uk/api/v1.0/sites
    description: "the WebTRIS site list as read for the fog reading (sha256 ff358e67…)"
  - kind: url
    value: "https://webtris.nationalhighways.co.uk/api/v1.0/reports/Daily?sites=1733&start_date=01012022&end_date=31122022&page=1&page_size=40000"
    description: "the daily 15-minute report for one site and year, requested for each of the 176 selected sites and each of 2022–2025; 704 responses, 651 holding rows (all 704 concatenated in name order, sha256 c6e80497…)"
---

National Highways, *WebTRIS*, read a third time. The
[city-ring reading](national-highways-webtris-2016-2025-motorway-august-peak-hour.md) found
that at 51 motorway sites around English cities, August's busiest average hour carried 0.924
of the weekday commuter peak. All of those sites lay near cities, and that reading left open
the holiday routes. This reading takes the roads into Devon and Cornwall. The sites were
chosen and the test written before any count was read.

## What was read

- **Sites.** Every WebTRIS site with status "Active", south of latitude 51.1° and west of
  longitude 3.0° W, that is a TMU site or a MIDAS site whose name ends A or B. TAME sites
  were left out. That gives 176 sites. Of these, 140 have at least one site-year that passes
  the completeness rule: 49 on the M5, 45 on the A30, 32 on the A38, 6 on the A35, 2 on the
  A303 and 6 on link roads at M5 junctions 29 and 31. TMU sites give one direction of one
  carriageway, as MIDAS sites do.
- **Hours.** The 15-minute rows for 2022–2025, summed to the local clock hour and complete
  with all four quarters present: 3,403,234 site-hours. Cars are the "0 - 520 cm" band.
- **Calendar.** English bank holidays from the Python `holidays` package.

## Set before running

The test is the city-ring test unchanged. For each site-year it takes the busiest average
clock hour of August, over all days, and divides it by the busiest average clock hour of
weekdays outside bank holidays in March–June and September–November. A site-year is kept if
every clock hour has at least 20 complete August days and 60 complete reference days. The
estimate is the median over site-years, with a 95% interval by bootstrap over sites, 1,000
draws.

- **Checks**, 400 draws each: 1. cars only; 2. day of week kept; 3. 22 July–31 August in
  place of August; 4. the share of the 30 highest hours in 22 July–31 August; 6. the busiest
  single hour; 7. the A30 alone; 8. the M5 alone; 9. Saturdays only, the busiest average
  August Saturday hour against the commuter peak; 10. these sites against the city-ring
  sites, as a difference of medians. Check 5 of the city-ring test, a split by years, was not
  repeated, because only 2022–2025 were read.
- **Reading rule.** An interval above 1 means that on these roads August's peak hour beats
  the commuter peak.
- **Expectation.** 1.05–1.30 for all vehicles, highest on the A30, and high on Saturdays.

## Primary result

| August peak ÷ commuter peak | Median | 95% interval | Site-years | Sites | Share above 1 |
|---|---:|---:|---:|---:|---:|
| **All vehicles** | **1.106** | **1.037–1.168** | 352 | 140 | 62% |

On the roads into the peninsula, August's busiest average hour carried about 11% more than
the busiest average spring or autumn weekday hour. By the rule set before running, the
holiday peak beats the commuter peak. That lies within the expected range.

| Check | Median | 95% interval | Site-years | Share above 1 |
|---|---:|---:|---:|---:|
| 1. Cars only | 1.135 | 1.060–1.191 | 352 | 70% |
| 2. Day of week kept | 1.127 | 1.103–1.160 | 331 | 87% |
| 3. 22 July–31 August | 1.085 | 1.020–1.135 | 384 | 60% |
| 6. Busiest single hour | 1.014 | 1.005–1.021 | 353 | 60% |
| 7. A30 | 1.260 | 1.045–1.373 | 121 | 74% |
| 8. M5 | 1.206 | 1.123–1.279 | 122 | 89% |
| 9. August Saturdays | 1.322 | 1.123–1.397 | 378 | 72% |

**4. Design hours.** On average 35.4% (31.7–40.2%) of a site-year's 30 highest hours fell in
22 July–31 August, a window of 11.2% of the year, over 243 site-years at 109 sites. At the
city-ring sites it was 12.5%.

**10. Against the city ring.** The median here is 0.183 (0.116–0.253) higher than at the
city-ring sites.

August Saturdays reached about 1.32 times the commuter peak. The single busiest hour of the
year differed far less, by 1.4%. So the holiday peak is a peak of many hours at a level
above the commuter peak, not one extreme hour.

## Checks after the primary result

Added after the primary result to see where the peak falls. They were not set before
running.

| Group | Median | Site-years | Sites |
|---|---:|---:|---:|
| A38 | 0.935 | 86 | 32 |
| A35 | 1.101 | 7 | 6 |
| Link roads at M5 junctions 29 and 31 | 0.951 | 14 | 6 |
| Northbound | 1.284 | 74 | |
| Southbound | 1.113 | 54 | |
| Eastbound | 1.000 | 120 | |
| Westbound | 0.996 | 104 | |

**Where the peak falls.** August's busiest weekday × hour cell was most often Friday
10:00–11:00, at 89 site-years, then Saturday 10:00–11:00 at 75, Saturday 11:00–12:00 at 31
and Saturday 09:00–10:00 at 14. Weekday commuting hours came next, at 12–13 each. The Friday
peaks were mostly eastbound or northbound, out of the peninsula. The Saturday peaks were
mostly southbound or westbound, into it.

The A38, which runs through Plymouth, stayed below its commuter peak. The east-west
roads split between the commuter traffic of Exeter, Plymouth and the Cornish towns and the
holiday traffic. The M5 northbound, the road out of the peninsula, gained most.

## Defects noticed

- **Link roads were let in.** The TMU rule takes every TMU site, and six of them are
  junction link roads, not main carriageway. Their median, 0.951, is below the primary, so
  leaving them out would raise it slightly.
- **Four years only**, 2022–2025, against eight in the city ring.
- **Flow, not demand.** Where a holiday Saturday queues, the count is capped by capacity and
  the ratio understates demand. Speeds were not read here.
- **The box is crude.** A latitude and longitude rule takes in Exeter's and Plymouth's
  commuter roads with the holiday routes, and leaves out the A303 east of 3° W and the
  M5 north of 51.1° N.
- **TMU and MIDAS sites differ.** They are different detector types, and the two were not
  compared at one place.
- **Cars are a length band**, and vehicles under 5.2 m include most vans. Caravans and
  trailers fall in longer bands.
