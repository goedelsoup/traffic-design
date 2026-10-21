---
name: "National Highways — WebTRIS traffic flow data, 15-minute reports at English motorway and South West trunk-road sites, 2016–2025, queue flow after breakdown in August against spring and autumn"
description: "The breakdown events of the queue-discharge reading at 30 city-ring motorway sites, and the same rule applied to 176 sites on the holiday routes into Devon and Cornwall; the mean flow while a queue lasted in August against March–June and September–November; whether holiday-month drivers discharge a queue more slowly, set before running, with the morning peak, pre-breakdown flow and the holiday window as checks."
type: dataset
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: url
    value: "https://webtris.nationalhighways.co.uk/api/v1.0/reports/Daily?sites=1733&start_date=01012016&end_date=31122016&page=1&page_size=40000"
    description: "the daily 15-minute reports of the fog reading, the same 298 non-empty responses (sha256 c9990fc2…)"
  - kind: url
    value: "https://webtris.nationalhighways.co.uk/api/v1.0/reports/Daily?sites=1733&start_date=01012022&end_date=31122022&page=1&page_size=40000"
    description: "the daily 15-minute reports of the South West holiday-route reading, the same 704 responses (sha256 c6e80497…)"
  - kind: url
    value: "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=EGLL&data=vsby&data=wxcodes&year1=2005&month1=1&day1=1&year2=2026&month2=1&day2=1&tz=Europe%2FLondon&format=onlycomma&latlon=no&missing=M&trace=T&direct=no&report_type=3&report_type=4"
    description: "Iowa Environmental Mesonet METAR visibility and present weather for the ten airports of the airport-visibility reading, used for the city-ring sites only"
---

National Highways, *WebTRIS*, read a seventh time. The capacity guidance in
[NCHRP 599](nchrp-599.md) lowers capacity where many drivers are infrequent visitors. It
measures that as queue discharge, against a weekday morning reference. The breakdown events
are those of the [queue-discharge reading](national-highways-webtris-2016-2025-motorway-queue-discharge-in-rain.md),
which had not been looked at by month. The South West sites are those of the
[holiday-route reading](national-highways-webtris-2022-2025-south-west-holiday-routes-august-peak-hour.md),
where August's peak hour carried 1.106 times the commuter peak.

## What was read

- **City ring.** The 4,449 breakdown events at 30 motorway sites near ten airports, weekdays
  outside bank holidays, 2016–2019 and 2022–2025, each with its airport weather condition.
- **South West.** The 15-minute rows of the 176 holiday-route sites, 2022–2025, all days of
  the week, ending 06:15–20:00: 7,786,887 quarter-hours. No weather was read for them.
- **Rule.** As in the queue-discharge reading. A breakdown is a quarter-hour below 40 mph
  after two at 50 mph or more. Queue flow is the mean volume while speed stays below 40 mph,
  over 2 to 8 quarter-hours. Pre-breakdown flow is the highest of the four quarter-hours
  before.

## Set before running

- **Primary.** City-ring sites, dry events only. August events against reference events in
  March–June and September–November. Strata are site × period: AM is a breakdown at or
  before 12:00, PM later. In each stratum, the median queue flow in August ÷ the median in
  the reference, kept with at least 4 August and 10 reference events. A site's ratio is the
  geometric mean of its kept strata, weighted by August events. The median over sites, with
  a 95% interval by bootstrap over sites, 1,000 draws.
- **Checks**, 400 draws: 1. all weather conditions; 2. AM strata only; 3. pre-breakdown
  flow; 4. 22 July–31 August in place of August; 5. in the reference months, PM ÷ AM queue
  flow per site, sites with 10 events in each; 6. the South West sites, all days, with no
  weather.
- **Reading rule.** An interval below 1 means August queues discharge less.
- **Expectation.** City ring 0.96–1.00, South West 0.90–0.98.

## Primary result

| August queue flow ÷ spring and autumn | Median | 95% interval | Sites | Share below 1 |
|---|---:|---:|---:|---:|
| **City ring, dry** | **1.011** | **0.995–1.037** | 15 | 40% |

The 15 sites held 229 dry August events and 1,684 in the reference months. By the rule set
before running, no August reduction is shown. The figure lies just above the expected range.

| Check | Median | 95% interval | Sites | Share below 1 |
|---|---:|---:|---:|---:|
| 1. All weather | 1.010 | 1.000–1.065 | 19 | 26% |
| 2. AM only | 1.067 | 0.967–1.091 | 5 | 20% |
| 3. Pre-breakdown flow | 0.995 | 0.975–1.011 | 15 | 60% |
| 4. 22 July–31 August | 0.998 | 0.988–1.022 | 16 | 56% |
| 5. Reference PM ÷ AM | 1.059 | 0.923–1.106 | 12 | 25% |
| 6. South West, all days | 1.022 | 0.984–1.108 | 18 | 39% |

The South West sites gave 2,186 events at 121 sites, 485 of them in August; 18 sites met the
thresholds. On the holiday routes too, August queues discharged no less than spring and
autumn ones, against the expectation. Afternoon queues in the reference months discharged no
less than morning ones, where NCHRP 599's one work zone had 0.929.

## Checks after the primary result

Added after the primary result, because the holiday traffic on the South West routes peaks on
Fridays and Saturdays. They were not set before running.

| South West | Median | 95% interval | Sites |
|---|---:|---:|---:|
| August Saturdays ÷ reference weekdays, 3 events a stratum | 0.967 | 0.883–1.030 | 4 |
| August weekends ÷ reference weekdays, 3 events a stratum | 0.946 | 0.883–1.084 | 5 |
| Pre-breakdown flow, all days | 1.032 | 1.013–1.089 | 18 |

Of the 485 August events, 195 began on a Friday, 104 on a Monday and 82 on a Saturday. The
weekend queues ran a few per cent below the weekday reference at four or five sites, with
intervals that span 1. Before breakdown, the South West's August flows were about 3% higher.

## August weekends against term-time weekends

Added on 2026-10-21, to set August weekend queues against weekend queues outside August
rather than against weekdays. The test was written before running, on the same South West
events. Strata need at least 3 August and 5 reference weekend events, and a result from fewer
than 5 sites is reported but not read.

| South West, weekend events | Median | 95% interval | Sites |
|---|---:|---:|---:|
| August weekends ÷ reference weekends | 1.000 | 0.990–1.101 | 3 |
| Saturdays only, 3 events each | 1.096 | 1.009–1.197 | 4 |
| Weekdays at the same 3 sites | 1.000 | 0.926–1.002 | 3 |
| Pre-breakdown flow, weekends | 0.980 | 0.966–1.028 | 3 |

Only 3 of the 18 sites hold enough weekend queues outside August: 44 reference weekend events
against 27 in August at those sites. By the rule set before running, nothing is read from these
figures. On these routes a weekend queue is mostly an August event, so the counts cannot set
August weekends against term-time ones.

## Defects noticed

- **Few sites.** Fifteen city-ring sites and 18 South West sites met the thresholds. A
  reduction of 1–2% is not excluded at either.
- **The defects of the queue-discharge reading hold.** The bottleneck's place is not known,
  a breakdown may be a passing wave, and lane closures are not in the data. Roadworks, if more
  frequent in summer, would lower August queue flow.
- **No weather for the South West.** Rain lowers queue flow by a few per cent. If August is
  drier than spring and autumn there, that would raise the August ratio.
- **A queue holds all its drivers.** A holiday driver population, if slower, slows the queue
  only in proportion to its share, and the commuters still in an August queue dilute it.
- **The reference months include half-terms and Easter** weekdays, as in the August
  peak-hour reading.
