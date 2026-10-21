---
name: "National Highways — WebTRIS traffic flow data, MIDAS 15-minute reports at English motorway sites near airports, 2016–2025, high flows in rain and on a wet road after rain"
description: "The 95th percentile of weekday daytime 15-minute volume in airport hours of rain and in dry hours within two hours of rain, each against fully dry hours in the same site and month, at 29 motorway sites that reach breakdown; how much of rain's capacity loss the wet surface carries, set before running, with free-flow speed as a check."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: "https://webtris.nationalhighways.co.uk/api/v1.0/reports/Daily?sites=1733&start_date=01012016&end_date=31122016&page=1&page_size=40000"
    description: "the daily 15-minute reports of the fog reading, the same 298 non-empty responses (sha256 c9990fc2…)"
  - kind: url
    value: "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=EGLL&data=vsby&data=wxcodes&year1=2005&month1=1&day1=1&year2=2026&month2=1&day2=1&tz=Europe%2FLondon&format=onlycomma&latlon=no&missing=M&trace=T&direct=no&report_type=3&report_type=4"
    description: "Iowa Environmental Mesonet METAR visibility and present weather, the files of the airport-visibility reading of STATS19, here for EGLL, EGKK, EGSS, EGGW, EGBB, EGCC, EGGD, EGGP, EGNM and EGNX"
---

National Highways, *WebTRIS*, read a fifth time, against the airport weather of the
[airport-visibility reading](dft-stats19-2005-2025-fog-hours-airport-visibility.md). The
sites are those of the [fog reading](national-highways-webtris-2016-2025-motorway-traffic-in-fog.md).
The freeway weather studies reviewed in [FHWA-HOP-07-073](fhwa-hop-07-073.md) measure
falling rain and not the state of the road. This reading separates rain from the hours just
after it, when the road is likely still wet and nothing is falling.

## What was read

- **Quarter-hours.** 15-minute rows with both `Total Volume` and `Avg mph`, on weekdays that
  are not English bank holidays, 06:00–19:59 local, 2016–2019 and 2022–2025: 2,547,183 at 55
  sites, of which 53 have airport weather.
- **Weather.** Each station-hour's lowest visibility and its present-weather codes.

## Set before running

- **Conditions** of the airport hour:
  - **Rain**: a code containing RA or DZ, with visibility of 1,000 m or more.
  - **Wet, not raining**: no precipitation code in the hour, visibility of 5 km or more, and
    a rain hour in one of the two hours before.
  - **Dry**: no precipitation code in the hour or the six before, and visibility of 5 km or
    more.
  - Any hour with snow, sleet or hail in it or the six hours before was left out on all
    sides.
- **High-flow measure.** For each site and calendar month, the 95th percentile of 15-minute
  volume in each condition, as a ratio to dry. A site-month is kept with at least 100
  quarter-hours in the condition and in dry. A site's ratio is the geometric mean over its
  kept months, weighted by the condition's quarter-hours.
- **Sites** kept if at least 2% of their dry quarter-hours ran below 40 mph, so that they
  reach breakdown: 30 of 53.
- **Primary.** The median site ratio for rain and for wet, each with a 95% interval by
  bootstrap over sites, 1,000 draws. The wet road's share of the rain loss is
  (1 − wet) ÷ (1 − rain), with the same bootstrap.
- **Checks**, 400 draws each: 1. the 99th percentile; 2. all sites, with no breakdown rule;
  3. free-flow speed, the mean `Avg mph` in quarter-hours below the site-month's dry 30th
  percentile of volume, as a difference from dry; 4. April–September only; 5. heavy rain,
  codes with +RA, +SHRA or +DZ, kept with at least 30 quarter-hours a month.
- **Reading rule.** A rain interval below 1 means rain lowers the measure. A wet interval
  below 1 means the wet surface lowers it alone. A share near 1 means the surface dominates,
  and near 0 that falling rain does.
- **Expectation.** Rain 0.90–0.97, wet 0.95–1.00, share 0.2–0.6.

## Primary result

| 95th-percentile flow against dry | Median | 95% interval | Sites |
|---|---:|---:|---:|
| **Rain** | **0.965** | **0.961–0.970** | 29 |
| **Wet, not raining** | **0.986** | **0.978–0.991** | 29 |
| **Wet road's share of the rain loss** | **0.41** | **0.23–0.64** | |

The kept sites held 913,683 dry quarter-hours, 206,030 in rain and 109,354 wet without
rain. By the rule set before running, rain lowers the high flows by about 3.5%. The wet road
alone lowers them by about 1.4%, about two-fifths of the rain loss. All three figures lie
within the expected ranges.

| Check | Rain | Wet, not raining | Sites |
|---|---:|---:|---:|
| 1. 99th percentile | 0.963 (0.962–0.966) | 0.981 (0.975–0.986) | 29 |
| 2. All sites | 0.970 (0.966–0.975) | 0.985 (0.982–0.991) | 52 |
| 3. Free-flow speed (mph) | −2.07 (−3.11 to −1.45) | −0.49 (−0.64 to −0.25) | 28 |
| 4. April–September | 0.961 (0.957–0.963) | 0.986 (0.976–0.993) | 28 |
| 5. Heavy rain | 0.897 (0.864–0.918) | | 13 |

At free flow, rain slowed traffic by about 2 mph and the wet road after it by about half a
mile an hour, a quarter of the rain figure. Heavy rain cut the high flows by about a tenth,
the size of the loss in the FHWA review.

## Checks after the primary result

Added after the primary result, to see whether lower demand could explain the lower high
flows. They were not set before running.

| Condition | Mean volume ÷ dry | Share of quarter-hours below 40 mph | Dry share |
|---|---:|---:|---:|
| Rain | 0.978 | 11.6% | 6.9% |
| Wet, not raining | 0.991 | 8.4% | 6.9% |

Mean flow was lower in rain too, by about 2%. Yet more of the rain quarter-hours ran
congested, about one in nine against one in fifteen dry. Lower demand alone would bring
fewer queues, not more, so the lower high flows read as lower capacity in at least part.
How much of the 3.5% is demand cannot be told from these counts.

## Defects noticed

- **A flow percentile is not capacity.** The 95th percentile of flow mixes capacity with
  demand. Capacity is properly read as the discharge rate from a queue, which needs
  breakdown events, not percentiles.
- **The road's state is inferred, not observed.** "Wet" means rain at the airport in the two
  hours before. The motorway may have dried, or not have been rained on.
- **Airport weather is not motorway weather.** The sites lie up to 15 km away. Showers are
  local, and a mismatch pulls every ratio towards 1.
- **Hourly weather against quarter-hours.** A rain hour may hold dry quarter-hours, and
  the other way round.
- **Darkness is not held apart.** Rain hours may fall in darkness more often than dry hours.
  The monthly strata do not remove that, but April–September, with less daytime darkness,
  gave the same figures. Of the 30 sites kept, one had no month that met the thresholds.
- **Heavy rain is rare** in the codes, at 3,422 quarter-hours, and reached the threshold at
  only 13 sites.
