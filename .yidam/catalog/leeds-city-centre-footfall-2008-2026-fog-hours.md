---
name: "Leeds City Council — Leeds city centre footfall data (hourly camera counts), 2008–2026, against METAR visibility at Leeds Bradford Airport"
description: "Hourly footfall at up to 16 Leeds city-centre counters in hours whose Leeds Bradford visibility was under 1,000 m, against hours of 10 km or more in the same counter, year, month, day type and clock hour; whether fog keeps people off foot in a British city centre, set before running."
type: dataset
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: url
    value: https://datamillnorth.org/dataset/leeds-city-centre-footfall-data
    description: "Data Mill North, Leeds City Council, \"Leeds city centre footfall data\"; the same 579 CSV files as the clock-change reading"
  - kind: url
    value: https://ckan.publishing.service.gov.uk/api/3/action/package_show?id=leeds-city-centre-footfall-data
    description: "the dataset's resource list as read from the government CKAN mirror, 582 resources (sha256 of the listing e2fea011…; of the 579 CSVs concatenated in name order 8d08e23f…)"
  - kind: url
    value: "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=EGNM&data=vsby&data=wxcodes&year1=2005&month1=1&day1=1&year2=2026&month2=1&day2=1&tz=Europe%2FLondon&format=onlycomma&latlon=no&missing=M&trace=T&direct=no&report_type=3&report_type=4"
    description: "Iowa Environmental Mesonet METAR visibility for Leeds Bradford (EGNM), the same file as the airport-visibility reading of STATS19"
---

Leeds City Council, *Leeds city centre footfall data*, open data on Data Mill North,
published under the Open Government Licence. The
[clock-change reading](leeds-city-centre-footfall-2008-2025-clock-change.md) describes the
files. Visibility is the Leeds Bradford record of the
[airport-visibility reading of STATS19](dft-stats19-2005-2025-fog-hours-airport-visibility.md),
which found fewer collisions per hour in fog on 20 and 30 mph roads.
[Counts on English roads](dft-raw-counts-2015-2025-traffic-in-fog-hours.md) found the cars
unchanged in fog. This reading asks whether fewer people walk. The measure and test were
written before any count was set against visibility.

## What was read

- **Counts.** Hourly in and out counts per counter, as in the files. From 2020, only the 8
  current counters, since five older names copy their profiles. 22 December–6 January and
  November 2020–July 2021 are left out. There are 785,812 counter-hours with a METAR hour.
- **Visibility.** The lowest visibility reported at Leeds Bradford in the clock hour, local
  time, with hours carrying any precipitation code left out. By the IEM station list the
  airport stands at 208 m. By its coordinates it is about 10 km north-west of the city centre.
- **Calendar.** English bank holidays from the Python `holidays` package, counted as Sundays.

## Set before running

- **Fog and clear.** A fog hour has visibility under 1,000 m, a clear hour 10 km or more.
  Hours in between are left out.
- **Primary.** A Mantel–Haenszel ratio of mean walkers per hour, fog against clear, within
  strata of counter × year × month × day type × clock hour. The 95% interval comes from a
  bootstrap over dates within year and month, 1,000 draws.
- **Checks** (400 draws). 1. Dense fog, under 200 m. 2. Commuting hours, 07:00–09:59 and
  16:00–18:59, against 10:00–15:59. 3. Weekdays against Saturdays, Sundays and holidays.
  4. Fog all day: day totals from 07:00 to 18:59 on days with every hour under 1,000 m, against
  days with every hour at 10 km or more.
- **Reading rule.** An interval below 1 means fewer people walk in fog.
- **Expectation.** Primary 0.92–1.00. Dense fog 0.88–1.00. Fog all day 0.85–1.00.

## Primary result

| Fog hour against clear hour | Ratio | 95% interval | Fog counter-hours | Fog dates |
|---|---:|---:|---:|---:|
| **Walkers, under 1,000 m** | **0.956** | **0.940–0.973** | 26,786 | 792 |

| Check | Ratio | 95% interval | Fog counter-hours | Fog dates |
|---|---:|---:|---:|---:|
| 1. Under 200 m | 0.956 | 0.932–0.983 | 9,767 | 355 |
| 2. Commuting hours | 0.969 | 0.955–0.985 | 7,141 | 436 |
| 2. 10:00–15:59 | 0.952 | 0.929–0.973 | 3,800 | 192 |
| 3. Weekdays | 0.955 | 0.937–0.973 | 19,750 | 576 |
| 3. Saturdays, Sundays and holidays | 0.960 | 0.924–0.999 | 7,036 | 216 |
| 4. Fog all day, day totals | 0.938 | 0.847–1.008 | 89 counter-days | 12 |

Every figure fell in its expected range. In a fog hour the city centre carried about 4% fewer
walkers than in a clear hour, about as much in dense fog, and a little less in the commuting
hours than in the middle of the day. Only 12 days were fogged all day, too few to read.

## Defects noticed

- **The airport's fog is not the centre's.** Leeds Bradford is higher and about 10 km away,
  so its fog is often cloud on the hills that the centre does not have. That pulls the ratios
  towards 1.
- **A retail core is not a street network.** The counters stand on shopping streets, where
  walking is the trip itself. Walking to a bus or a car is not counted apart.
- **Missing hours are absent.** The files leave out missing days rather than marking them, so
  a camera dark in fog would not show.
- **Fog has a season and a time of day.** Strata hold month and clock hour, but a fog hour can
  still differ from a clear one in cold and in light within them.
