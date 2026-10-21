---
name: "Department for Transport — road traffic raw manual counts, England 2015–2019 and 2022–2025, cars and pedal cycles in fog hours near airports, against METAR visibility"
description: "Hourly car and pedal-cycle counts at DfT manual count points within 15 km of 13 English airports, in hours whose airport visibility was under 1,000 m against hours of 10 km or more, each hour taken against the same count's clear afternoon; whether fog keeps traffic off ordinary roads, set before running."
type: dataset
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: url
    value: "https://storage.googleapis.com/dft-statistics/road-traffic/downloads/data-gov-uk/dft_traffic_counts_raw_counts.zip"
    description: "DfT raw manual counts for Great Britain, one row per count point, direction, date and hour, dated June 2026 inside the archive (sha256 8b5ff900…)"
  - kind: url
    value: "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=EGLL&data=vsby&data=wxcodes&year1=2005&month1=1&day1=1&year2=2026&month2=1&day2=1&tz=Europe%2FLondon&format=onlycomma&latlon=no&missing=M&trace=T&direct=no&report_type=3&report_type=4"
    description: "Iowa Environmental Mesonet METAR visibility, the same files as the airport-visibility reading of STATS19"
---

Department for Transport, *road traffic raw counts*, read against airport visibility. The
[airport-visibility reading of STATS19](dft-stats19-2005-2025-fog-hours-airport-visibility.md)
found 0.913 times the collisions per hour in fog on 20 and 30 mph roads, and could not say
whether fewer trips gave it. [WebTRIS](national-highways-webtris-2016-2025-motorway-traffic-in-fog.md)
counted motorways and [Zürich's counts](zurich-motor-traffic-counts-2014-2025-fog-hours.md)
a foreign city. This reading counts ordinary English roads. The measure and test were written
before any count was read.

## What was read

- **Counts.** DfT manual counts in England, 2015–2019 and 2022–2025, at count points within
  15 km of one of 13 English airports, each point taken by its nearest airport. Cars and taxis,
  and pedal cycles, are summed over both directions for each hour. Only counts holding all
  twelve hours from 07:00 to 18:00 are kept: 11,606 counts at 4,315 points.
- **Weather.** The METAR hours of the STATS19 reading: the lowest visibility reported in the
  clock hour, with hours carrying any precipitation code left out.
- **Count dates.** Weekdays in term time only, by the
  [primary-schools reading](dft-raw-counts-2015-2025-cars-beside-primary-schools.md). So the
  fog hours are mornings in March to June and September to October.

## Set before running

- **Fog and clear.** A fog hour has airport visibility under 1,000 m, a clear hour 10 km or
  more. Hours in between are left out.
- **Within the count.** Each count has a reference, its mean hourly count from 12:00 to 17:59.
  A count is used only if all six reference hours are free of fog and precipitation, which
  leaves 7,545 counts. Each other hour is taken as its count over the reference. This removes
  the size of the road.
- **Estimator.** A ratio of means of that share, fog hours against clear hours, within strata
  of airport × road type (Major or Minor) × clock hour × month. Strata are pooled with weights
  of fog × clear ÷ all hours. The 95% interval is by bootstrap over airport-dates within
  airport, 1,000 draws for the primary and 400 for the checks.
- **Checks.** Pedal cycles, in counts averaging at least one cycle an hour in the reference.
  Minor roads only. Hours 07:00–09:59 only. Dense fog, under 200 m.
- **Reading rule.** An interval below 1 means fog keeps that traffic off in the fog hour.
- **Expectation.** Cars 0.96–1.04. Cycles 0.75–0.98. Cars in dense fog 0.93–1.03.

## Primary result

| Fog hour against clear hour, same airport, road type, hour and month | Ratio | 95% interval | Fog hours | Airport-dates |
|---|---:|---:|---:|---:|
| **Cars, under 1,000 m** | **1.002** | **0.963–1.039** | 449 | 151 |

| Check | Ratio | 95% interval | Fog hours | Airport-dates |
|---|---:|---:|---:|---:|
| 1. Pedal cycles | 0.928 | 0.839–1.038 | 337 | 124 |
| 2. Cars, Minor roads | 0.999 | 0.949–1.050 | 289 | 105 |
| 3. Cars, 07:00–09:59 | 1.001 | 0.959–1.039 | 407 | 148 |
| 3. Pedal cycles, 07:00–09:59 | 0.938 | 0.852–1.035 | 304 | 121 |
| 4. Cars, under 200 m | 0.973 | 0.918–1.028 | 161 | 62 |

Every figure fell in its expected range. Fog kept no cars off these roads, within about 4%
either way. The cycle figure is about 7% lower, but its interval holds 1, so a fall in cycling
in fog is not shown. Of 233 counts with a fog hour, 144 were on Minor roads and 89 on Major.
Fog hours fell from 07:00 to 11:00, most at 07:00 and 08:00.

## Defects noticed

- **The airport's fog is not the road's.** Up to 15 km away, a count may be in clear air
  while the airport is fogged, which pulls every ratio towards 1.
- **Clear afternoons only.** A count enters only if its afternoon was clear, so all-day fog is
  left out, and the reading is of morning fog that lifts.
- **No urban flag.** The counts give road type, not speed limit, so these roads are not only
  the 20 and 30 mph roads of the STATS19 figure.
- **Term-time weekdays, 07:00–18:59.** No weekends, evenings or nights, when most fog falls.
- **Few fog hours.** 151 airport-dates in all, so the interval is wider than the motorway
  reading's.
