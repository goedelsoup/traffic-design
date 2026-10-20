---
name: "National Highways — WebTRIS traffic flow data, MIDAS 15-minute reports at 53 English motorway sites near airports, 2016–2025, against METAR wind gusts"
description: "Hourly motorway volume, heavy-goods volume and mean speed in hours whose airport peak wind or gust reached 35 kt (65 km/h), against hours under 12 kt in the same site, month, day type and hour; whether strong wind keeps traffic or lorries off a motorway, or slows it, set before running."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: "https://webtris.nationalhighways.co.uk/api/v1.0/reports/Daily?sites=1733&start_date=01012016&end_date=31122016&page=1&page_size=40000"
    description: "the daily 15-minute reports of the fog reading, the same 298 non-empty responses (sha256 c9990fc2…)"
  - kind: url
    value: "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=EGLL&data=sknt&data=gust&data=wxcodes&year1=2016&month1=1&day1=1&year2=2026&month2=1&day2=1&tz=Europe%2FLondon&format=onlycomma&latlon=no&missing=M&trace=T&direct=no&report_type=3&report_type=4"
    description: "Iowa Environmental Mesonet METAR wind speed, gust and weather codes for one airport, requested for each of EGLL, EGKK, EGSS, EGGW, EGBB, EGCC, EGGD, EGGP, EGNM and EGNX, 2016–2025 (the ten files concatenated in that order, sha256 3c113180…)"
---

National Highways, *WebTRIS*, read a fourth time, against airport wind. The sites and counts
are those of the [fog reading](national-highways-webtris-2016-2025-motorway-traffic-in-fog.md).
The [gust reading of STATS19](dft-stats19-2005-2025-wind-gusts-era5.md) found that total
injury collisions did not rise on days of strong gusts, and it could not tell whether
traffic stayed off or drivers slowed. This reading asks that of the traffic.

## What was read

- **Counts.** The 15-minute rows of the 55 MIDAS main-carriageway sites, 2016–2019 and
  2022–2025, summed to the hour and complete with all four quarters. Heavy goods are the
  "1160+ cm" length band, complete when all four quarters have it. Speed is `Avg mph`,
  weighted by volume. 53 sites have data.
- **Wind.** METAR reports from the airport each site belongs to. A station-hour's peak is the
  highest of the sustained speed and the gust over the hour's reports, in knots. A report
  with no gust counts its sustained speed. Precipitation codes as in the
  [airport-visibility reading](dft-stats19-2005-2025-fog-hours-airport-visibility.md).

## Set before running

- **Exposure.** An hour whose peak reached 35 kt (65 km/h). **Comparison**: an hour under
  12 kt. Hours between were left out. In the primary test, neither side has a precipitation
  code in the hour.
- **Estimator.** A Mantel–Haenszel-type ratio of mean hourly volume over strata of site ×
  year-month × day type × clock hour. A 95% interval by bootstrap over airport-dates within
  airport × year-month, 1,000 draws.
- **Checks**, 400 draws each: 1. a peak of 45 kt (83 km/h) and over; 2. heavy goods volume;
  3. speed, as a stratified difference in mph; 4. rain allowed on both sides; 5. speed at
  night, 22:00–05:59; 6. each airport alone, 200 draws.
- **Reading rule.** A volume interval below 1 means wind keeps traffic off. A speed
  interval below 0 means it slows traffic.
- **Expectation.** Volume 0.95–1.00, heavy goods 0.85–1.00, speed −1 to −3 mph.

## Primary result

| Peak wind 35 kt and over, dry | Ratio | 95% interval | Wind site-hours | Comparison site-hours |
|---|---:|---:|---:|---:|
| **Volume** | **0.976** | **0.967–0.990** | 5,220 | 32,719 |

The wind hours fall on 492 airport-dates at all ten airports, mostly in December to March.
By the rule set before running, strong wind keeps traffic off, by about 2.4%.

| Check | Result | 95% interval | Wind site-hours |
|---|---:|---:|---:|
| 1. Volume, 45 kt and over | 0.962 | 0.939–0.992 | 433 |
| 2. Heavy goods volume | 0.975 | 0.957–0.995 | 5,220 |
| 3. Speed (mph) | −0.43 | −0.81 to −0.05 | 5,212 |
| 4. Volume, rain allowed | 0.971 | 0.962–0.984 | 9,289 |
| 5. Night speed (mph) | +0.29 | −0.18 to +0.79 | 1,097 |

**6. By airport**, volume: Heathrow 0.975, Gatwick 0.928, Stansted 0.970, Luton 0.973,
Birmingham 1.010, Manchester 0.994, Bristol 0.960, Liverpool 0.955, Leeds Bradford 1.010,
East Midlands 0.984. Eight of ten were below 1, and four had intervals that excluded 1.

Volume fell within the expected range. Heavy goods fell no more than all traffic, below the
range expected for them. Speed fell by less than expected, and not at night.

## Checks after the primary result

Added after the primary result. Not set before running.

| Check | Ratio | 95% interval | Wind site-hours |
|---|---:|---:|---:|
| Volume, peak 25 kt and over, dry | 0.988 | 0.982–0.993 | 26,401 |

Traffic falls a little more with each step of wind: about 1% at 25 kt and over, 2.4% at
35 kt, 3.8% at 45 kt.

## Defects noticed

- **Wind at the airport is not wind on the motorway.** Airports are open and exposed. A
  motorway in a cutting may feel far less, and a viaduct more.
- **Lorries are a length band.** Over 11.6 m holds articulated lorries, coaches and long
  rigid lorries. High-sided
  rigid lorries and vans, which may be the ones that stay off, fall in shorter bands.
- **No closures.** Bridge closures and wind restrictions on high-sided vehicles are not in
  the data, and the sites were not checked for bridges.
- **The calm comparison is a weather type of its own.** Calm hours include fog and frost,
  which were not excluded. Fog changed volume by less than 1% in the fog reading.
- **Windy hours cluster in winter storms.** A storm warning may keep people at home on the
  whole day, not only in the windy hours, and the stratum's other days carry that.
- **Ten airports, all English**, 2016–2019 and 2022–2025.
