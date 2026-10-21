---
name: "National Highways — WebTRIS traffic flow data, TMU 15-minute reports on the two Severn crossings, 2019 and 2022–2025, against Bristol Airport wind gusts"
description: "Hourly volume and heavy-goods volume on the M48 Severn Bridge route and the M4 Prince of Wales Bridge route, in hours whose Bristol Airport peak wind or gust reached 25, 35 or 45 kt, against hours under 12 kt in the same site, month, day type and hour, each set against six open M5 sites over the same hours; at what airport gust a long bridge starts to lose traffic, set before running."
type: dataset
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: url
    value: "https://webtris.nationalhighways.co.uk/api/v1.0/reports/Daily?sites=9362&start_date=01012019&end_date=31122019&page=1&page_size=40000"
    description: "the daily 15-minute report for one site and year, requested for each of sites 9360, 9361, 9362, 9363, 7450 and 7451 and each of 2016–2019 and 2022–2025; 48 responses, 42 holding rows (all 48 concatenated in name order, sha256 f637a43c…)"
  - kind: url
    value: "https://webtris.nationalhighways.co.uk/api/v1.0/reports/Daily?sites=18049&start_date=01012022&end_date=31122022&page=1&page_size=40000"
    description: "the comparison sites' reports, the six Bristol Airport sites of the fog reading among its 298 non-empty responses (sha256 c9990fc2…)"
  - kind: url
    value: "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=EGGD&data=sknt&data=gust&data=wxcodes&year1=2016&month1=1&day1=1&year2=2026&month2=1&day2=1&tz=Europe%2FLondon&format=onlycomma&latlon=no&missing=M&trace=T&direct=no&report_type=3&report_type=4"
    description: "Iowa Environmental Mesonet METAR wind speed, gust and weather codes for Bristol Airport, the EGGD file of the strong-wind reading (ten files together, sha256 3c113180…)"
---

National Highways, *WebTRIS*, read for two long bridges. The
[strong-wind reading](national-highways-webtris-2016-2025-motorway-traffic-in-strong-wind.md)
found that open motorway near ten airports lost about 2.4% of its traffic in hours of 35 kt
peak wind, and its sites were not checked for bridges. This reading takes the two motorway
crossings of the Severn estuary between England and Wales, and asks when they lose traffic
beyond what open road loses in the same hours. The sites, bands and test were written before
any count at the crossings was read.

## What was read

- **Crossing sites.** WebTRIS TMU sites, each one direction of one carriageway:
  - Severn Bridge route, M48 between junctions 2 and 1: 9362 eastbound, and 9363 westbound,
    listed as "within J2".
  - Prince of Wales Bridge route, M4 between junctions 23 and 22: 9360 eastbound, 9361
    westbound.
  - Downstream, on the English side after each route: 7450, M4 eastbound J22–J21, and 7451,
    M48 eastbound J1 to the M4.
  - The four crossing sites hold no volumes before 2019. 9363 holds 71 quarter-hours in 2023.
- **Comparison.** The six Bristol Airport MIDAS sites of the
  [fog reading](national-highways-webtris-2016-2025-motorway-traffic-in-fog.md), on the M5
  13–14 km from the airport. None is a bridge.
- **Hours.** 15-minute rows summed to the hour, complete with all four quarters. Heavy goods
  are the "1160+ cm" band, complete with all four quarters.
- **Wind.** Bristol Airport (EGGD) METAR. A station-hour's peak is the highest of sustained
  speed and gust over its reports, in knots, as in the strong-wind reading.

## Set before running

- **Bands.** Hours whose peak reached 25, 35 or 45 kt, against hours under 12 kt. Rain is
  allowed on both sides, and all 24 hours are used.
- **Estimator.** The strong-wind reading's ratio of mean hourly volume over strata of site ×
  year-month × day type × clock hour. It is computed for the crossing group and for the
  comparison group over the same airport hours. The **contrast** is crossing ÷ comparison.
  The 95% interval is by bootstrap over airport-dates within year-month, with one draw shared
  by both groups: 1,000 draws for the primary, 400 for the checks.
- **Primary.** Heavy goods on the M48 Severn Bridge route at 35 kt and over, as a contrast.
- **Checks.**
  1. M48 heavy goods at 25 and 45 kt.
  2. M48 volume at 25, 35 and 45 kt.
  3. M4 Prince of Wales route heavy goods and volume at each band.
  4. M48 heavy goods at 35 kt in dry hours only.
  5. The downstream sites at 35 and 45 kt.
- **Reading rule.** A contrast interval below 1 means the crossing loses more than open
  motorway in that band. The lowest band whose heavy-goods interval lies below 1 is where the
  crossing starts to matter, at airport scale. A contrast above 1 on the M4 route reads as
  diverted traffic.
- **Expectation.** M48 heavy goods 0.7–0.95 at 35 kt and well below that at 45 kt. M48 volume
  nearer 1. M4 heavy goods 1.0–1.2 at 45 kt.

## Primary result

| M48 Severn Bridge route, peak 35 kt and over | Contrast | 95% interval | M48 ratio | Comparison ratio | Wind site-hours |
|---|---:|---:|---:|---:|---:|
| **Heavy goods** | **0.390** | **0.284–0.536** | 0.377 | 0.966 | 448 |

In hours of 35 kt peak wind at Bristol Airport, the Severn Bridge route carried about two
fifths of its calm-hour heavy goods. The M5 sites carried 97%. By the rule set before running,
the bridge loses far more than open motorway at 35 kt. The fall is much larger than expected.

| Check | Contrast | 95% interval | Wind site-hours |
|---|---:|---:|---:|
| 1a. M48 heavy goods, 25 kt | 0.949 | 0.661–1.473 | 2,148 |
| 1b. M48 heavy goods, 45 kt | 0.178 | 0.000–0.636 | 40 |
| 2. M48 volume, 25 kt | 0.781 | 0.708–0.875 | 2,148 |
| 2. M48 volume, 35 kt | 0.446 | 0.351–0.567 | 448 |
| 2. M48 volume, 45 kt | 0.222 | 0.000–0.639 | 40 |
| 3. M4 heavy goods, 25 kt | 1.035 | 1.010–1.061 | 3,386 |
| 3. M4 volume, 25 kt | 1.058 | 1.032–1.081 | 3,386 |
| 3. M4 heavy goods, 35 kt | 1.022 | 0.937–1.107 | 685 |
| 3. M4 volume, 35 kt | 1.058 | 0.981–1.136 | 685 |
| 3. M4 heavy goods, 45 kt | 0.606 | 0.353–1.115 | 50 |
| 3. M4 volume, 45 kt | 0.760 | 0.481–1.115 | 50 |
| 4. M48 heavy goods, dry, 35 kt | 0.457 | 0.289–0.618 | 202 |
| 5. 7450 volume, 35 kt | 1.082 | 1.022–1.147 | 472 |
| 5. 7450 volume, 45 kt | 1.415 | 1.120–1.879 | 30 |
| 5. 7451 volume, 35 kt | 0.655 | 0.592–0.735 | 472 |
| 5. 7451 heavy goods, 35 kt | 0.879 | 0.833–0.930 | 472 |

All vehicles fell on the M48 about as much as heavy goods did, against the expectation that
volume would stay nearer 1. At 25 kt the M48 had already lost about a fifth of its traffic,
and the M4 route had gained about 6%. The M4 site after the crossing, 7450, gained too. At
45 kt there are 40 wind site-hours and the intervals are wide. The downstream M48 site, 7451,
lost less of its heavy goods than of all traffic.

## Checks after the primary result

Added after the primary result, to find where the fall begins. They were not set before
running. Each band is set against hours under 12 kt.

| Peak band | M48 volume | M48 heavy goods | M4 volume | M48 site-hours |
|---|---:|---:|---:|---:|
| 20–25 kt | 0.913 (0.866–0.973) | 0.934 (0.876–1.007) | 1.025 (1.006–1.042) | 916 |
| 25–30 kt | 0.893 (0.844–0.968) | 0.960 (0.790–1.277) | 1.045 (1.027–1.062) | 985 |
| 30–35 kt | 0.789 (0.684–0.910) | 1.223 (0.674–2.146) | 1.074 (1.041–1.105) | 715 |
| 35–40 kt | 0.503 (0.411–0.605) | 0.454 (0.347–0.588) | 1.083 (1.021–1.145) | 312 |
| 40 kt and over | 0.267 (0.117–0.445) | 0.231 (0.081–0.427) | 0.979 (0.825–1.110) | 136 |

Each figure is a contrast against the comparison sites.

**Near-closure hours.** These are M48 site-hours with under a tenth of the calm mean volume
for the same site, clock hour and day type:

| Peak band | Near-closure hours | Share |
|---|---:|---:|
| Under 12 kt | 1,511 of 39,664 | 3.8% |
| 25–30 kt | 154 of 1,018 | 15.1% |
| 30–35 kt | 218 of 767 | 28.4% |
| 35–40 kt | 183 of 343 | 53.4% |
| 40 kt and over | 99 of 139 | 71.2% |

**By direction**, M48 volume at 35 kt: 9362 eastbound 0.314 (0.210–0.422), 9363 westbound
0.643 (0.536–0.803).

The fall in all traffic starts in the 20–25 kt band and steepens past 35 kt. It comes from
hours in which the route carries almost nothing, and those hours grow with the wind. The
heavy-goods figures below 35 kt are too noisy to place an onset of their own. Traffic moved
to the Prince of Wales route from 20 kt to 40 kt. At 40 kt and over that gain was gone.

## Split by the end of filtering

Added on 2026-10-21, after the operator's
[wind management page](national-highways-severn-bridges-wind-management.md) was read. It says
lorries, motorcycles and high-sided vehicles were filtered on the M48 until "late 2019", and
that the bridge now closes to all traffic above 40 kt. The test was written before running:
in 2019, heavy goods should fall more than all traffic, and from 2022 the two should fall
alike. The six M5 sites hold no hours before 2022, so before any result was read the measure
was changed to the M48's own ratios, with no comparison group. Period A is January to
September 2019, and site 9362 starts in April. Period B is 2022–2025. 400 draws.

| M48, peak band | Period | Volume ratio | Heavy-goods ratio | Heavy goods ÷ volume | Wind site-hours |
|---|---|---:|---:|---:|---:|
| 30 kt and over | A, 2019 | 0.786 (0.617–1.099) | 0.753 (0.515–1.053) | 0.957 (0.724–1.150) | 186 |
| 30 kt and over | B, 2022–2025 | 0.555 (0.468–0.686) | 0.931 (0.441–1.825) | 1.679 (0.885–2.791) | 859 |
| 35 kt and over | A, 2019 | 0.592 (0.423–0.913) | 0.556 (0.264–0.836) | 0.939 (0.514–1.136) | 93 |
| 35 kt and over | B, 2022–2025 | 0.288 (0.194–0.414) | 0.232 (0.145–0.339) | 0.806 (0.642–0.983) | 319 |

| Near-closure hours | A, 2019 | B, 2022–2025 |
|---|---:|---:|
| Under 12 kt | 397 of 7,204, 5.5% | 846 of 29,382, 2.9% |
| 30–35 kt | 10 of 94, 10.6% | 199 of 591, 33.7% |
| 35 kt and over | 23 of 97, 23.7% | 255 of 349, 73.1% |

Neither expectation held. In 2019 heavy goods fell no more than all traffic. From 2022, at
35 kt and over, they fell somewhat more. The two periods differ instead in how often the
bridge carried almost nothing: at 35 kt and over, about a quarter of hours in 2019 against
nearly three quarters from 2022. Period A has 93 wind site-hours at 35 kt and covers nine
months.

## Defects noticed

- **The airport is 22–26 km from the crossing sites.** The kt figures are airport readings,
  not the wind on the deck.
- **No closure log.** Closures and restrictions on high-sided vehicles are inferred from
  counts. Near-empty hours also come from overnight works, which is why 3.8% of calm hours
  were near-empty.
- **Heavy goods are a length band.** High-sided vans and rigid lorries under 11.6 m fall in
  shorter bands, so a restriction aimed at them alone would show in all-vehicle volume.
- **Five years at most**, 2019 and 2022–2025, with gaps. 9363 is almost missing in 2023, and
  9362 and 9363 are listed at junction 2, not on the bridge span.
- **The comparison sites are on the M5, 13–14 km from the airport**, not beside the
  crossings, and they have their own exposure.
- **The comparison sites hold no hours before 2022.** Each group's ratio is taken over its own
  strata, so the crossings' 2019 hours are set against comparison hours from 2022–2025 only.
  Noticed on 2026-10-21.
- **Rain allowed.** Storm hours bring rain, and the comparison sites share the same airport
  hours.
