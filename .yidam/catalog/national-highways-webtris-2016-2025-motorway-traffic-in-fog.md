---
name: "National Highways — WebTRIS traffic flow data, MIDAS 15-minute reports at 53 English motorway sites near airports, 2016–2025, against METAR visibility"
description: "Hourly motorway volume and mean speed at main-carriageway MIDAS sites within 15 km of 10 English airports, in hours whose airport visibility was under 1,000 m against hours of 10 km or more in the same site, month, day type and hour; how much traffic fog keeps off a motorway and how much it slows, set before running."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://webtris.nationalhighways.co.uk/api/v1.0/sites
    description: "the WebTRIS site list, 20,076 sites with status and coordinates, as read (sha256 ff358e67…)"
  - kind: url
    value: "https://webtris.nationalhighways.co.uk/api/v1.0/reports/Daily?sites=1733&start_date=01012016&end_date=31122016&page=1&page_size=40000"
    description: "the daily 15-minute report for one site and year, here M56/8142A; requested for each selected site and each of 2016–2019 and 2022–2025 (the 298 non-empty responses concatenated in file order, sha256 c9990fc2…)"
  - kind: url
    value: "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=EGLL&data=vsby&data=wxcodes&year1=2005&month1=1&day1=1&year2=2026&month2=1&day2=1&tz=Europe%2FLondon&format=onlycomma&latlon=no&missing=M&trace=T&direct=no&report_type=3&report_type=4"
    description: "Iowa Environmental Mesonet METAR visibility, the same files as the airport-visibility reading of STATS19"
---

National Highways, *WebTRIS*, the public API to traffic counts on the strategic road network
in England, read here for the first time. MIDAS sites are induction loops on motorway lanes.
The daily report gives, for each 15 minutes, vehicle counts by length band, a total volume
and an average speed. Visibility is the airport METAR record of the
[airport-visibility reading of STATS19](dft-stats19-2005-2025-fog-hours-airport-visibility.md),
which found 0.993 (0.906–1.080) times the motorway collisions per hour in fog. That reading
left open how much traffic fog keeps off the road.

## What was read

- **Sites.** For each English airport of that reading, the six nearest WebTRIS sites within
  15 km that were active, had a description beginning "MIDAS" and had a name ending A or B,
  the main carriageway. The A-or-B rule was added before any count was read, after the first
  pick turned out to hold slip-road loops. Bournemouth, Newcastle and Teesside have none
  within 15 km, and Liverpool has one. That gives 55 sites on the M1, M4, M5, M11, M23, M42,
  M56, M62 and M621, of which 53 have complete hours that match a fog or comparison hour.
  Most of the Heathrow, Gatwick and Leeds sites hold data only from 2022 or later.
- **Counts.** 15-minute rows for 2016–2019 and 2022–2025, with 2020–2021 left out because of
  COVID. An hour is complete with all four quarters present: 1,585,474 complete site-hours.
  Volume is the sum of the four totals. Speed is the four quarters' `Avg mph`, weighted by
  volume. Clear hours averaged 61.5 mph, with a median of 2,260 vehicles an hour.

## Set before running

- **Exposure.** As in the STATS19 reading: a fog hour has airport visibility under 1,000 m, a
  comparison hour 10 km or more, and hours with precipitation are left out on both sides.
- **Primary.** A Mantel–Haenszel-type ratio of mean hourly volume, fog against comparison,
  within strata of site × year × month × day type × clock hour. The 95% interval comes from a
  bootstrap over airport-dates within airport, year and month, 1,000 draws.
- **Checks** (400 draws each). 1. Dense fog, under 200 m. 2. Peak hours (07:00–09:59 and
  16:00–18:59) against the rest. 3. Weekdays against Saturdays, Sundays and holidays.
  4. Mean speed, as a stratified difference, over all hours and over 22:00–05:59.
- **Reading rule.** An interval below 1 means fog keeps traffic off.
- **Expectation.** Volume 0.93–1.00; speed 2–8 mph lower.

## Primary result

| Comparison | Estimate | 95% interval | Fog site-hours |
|---|---:|---:|---:|
| **Volume, fog under 1,000 m** | **0.996** | **0.988–1.004** | 25,337 |
| 1. Volume, dense fog under 200 m | 0.994 | 0.982–1.005 | 10,540 |
| 2a. Volume, peak hours | 0.989 | 0.977–1.000 | 6,393 |
| 2b. Volume, other hours | 1.001 | 0.993–1.010 | 18,944 |
| 3a. Volume, weekdays | 0.999 | 0.990–1.008 | 17,462 |
| 3b. Volume, Saturdays, Sundays and holidays | 0.983 | 0.961–1.006 | 7,875 |
| 4a. Speed, all hours (mph) | −0.51 | −0.72 to −0.32 | 25,250 |
| 4b. Speed, 22:00–05:59 (mph) | −0.31 | −0.47 to −0.10 | 12,194 |

Comparison hours: 160,943 for volume. By the rule set before running, fog does not keep
traffic off these motorways: the interval holds 1, at the top of the expected range. Mean
speed fell by about half a mile an hour, far less than expected.

## Checks after the primary result

Added after the primary result, because the slowing was much smaller than expected and the
fog is measured at the airport, not on the road. They were not set before running.

| Check | Estimate | 95% interval |
|---|---:|---:|
| Speed, dense fog, all hours | −0.80 mph | −1.16 to −0.54 |
| Speed, dense fog, 22:00–05:59 | −0.44 mph | −0.67 to −0.18 |
| 34 sites within 4 km of the airport, volume | 0.995 | 0.983–1.007 |
| Same sites, speed | −0.50 mph | −0.70 to −0.25 |
| Same sites, dense fog, speed | −0.86 mph | −1.20 to −0.52 |

By airport (100 draws), speed ran from +0.28 mph at Birmingham to −1.34 mph at Heathrow and
−1.21 mph at Liverpool. Six of the ten were below zero with an interval that excludes it.

## Defects noticed

- **Fog at the airport is not fog on the motorway.** In the STATS19 reading, police coded fog
  on fewer than a quarter of collisions in airport-fog hours. Where the motorway is clear the
  difference is pulled to zero, so the slowing in fog proper is larger than measured. Sites
  within 4 km gave the same figures.
- **Mean speed of all vehicles over 15 minutes.** A few drivers slowing hard, or a
  speed-limit change shown on gantries, is diluted. Signals set on the gantries in fog are
  not in the data.
- **Few years at some sites.** Heathrow, Gatwick and Leeds sites have only 2022–2025.
- **Motorways only.** WebTRIS covers the strategic network. It says nothing on how much
  traffic fog keeps off town streets, where the STATS19 ratio was lowest.
- **Ten airports, all English.**
