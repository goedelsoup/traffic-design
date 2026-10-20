---
name: "Stadt Zürich — Daten der Verkehrszählung zum motorisierten Individualverkehr (Stundenwerte), 2014–2019 and 2022–2025, against METAR visibility at Zürich airport"
description: "Hourly motor-vehicle counts at 221 measuring sites on the City of Zürich's streets, in hours whose visibility at Zürich airport was under 1,000 m against hours of 10 km or more in the same site, month, day type and hour; how much traffic fog keeps off city streets, set before running."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://data.stadt-zuerich.ch/dataset/sid_dav_verkehrszaehlung_miv_od2031
    description: "the dataset page on the City of Zürich open-data portal; yearly CSVs sid_dav_verkehrszaehlung_miv_OD2031_<year>.csv for 2014–2019 and 2022–2025 were read (sha256 of 2014 71752db5…, 2019 36dddba4…, 2025 844c425a…)"
  - kind: url
    value: "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=LSZH&data=vsby&data=wxcodes&year1=2014&month1=1&day1=1&year2=2026&month2=1&day2=1&tz=Europe%2FZurich&format=onlycomma&latlon=no&missing=M&trace=T&direct=no&report_type=3&report_type=4"
    description: "Iowa Environmental Mesonet METAR and SPECI reports for Zürich airport (LSZH), visibility and present weather in local time, 2014–2025 (sha256 3881792b…)"
  - kind: url
    value: https://data.stadt-zuerich.ch/dataset/sid_dav_strassenverkehrsunfallorte
    description: "the city's police-recorded accident locations since 2011, downloaded as RoadTrafficAccidentLocations.csv and read only for its fields, which hold no date"
---

City of Zürich, Dienstabteilung Verkehr, hourly counts of motor vehicles at the city's
induction-loop measuring sites, open data, read here for the first time. Each row is one
measuring site (`MSID`), one direction, one hour, with `AnzFahrzeuge` the vehicles counted and
`AnzFahrzeugeStatus` whether it was measured. The visibility source and rules are those of the
[British airport-visibility reading](dft-stats19-2005-2025-fog-hours-airport-visibility.md)
and the [motorway reading](national-highways-webtris-2016-2025-motorway-traffic-in-fog.md),
with Zürich airport at Kloten, about 10 km north of the city centre.

## What was read

- **Counts.** 14,860,670 measured site-hours at 221 measuring sites, 2014–2019 and 2022–2025.
  2020–2021 were left out because of COVID. `MessungDatZeit` is the start of the local hour.
  Rows not "Gemessen" (measured) were dropped.
- **Visibility.** 207,639 reports from Zürich airport. A clock hour's visibility is the lowest
  of its reports.
- **Calendar.** Public holidays of the canton of Zürich from the Python `holidays` package.

The city's accident data, *Polizeilich registrierte Verkehrsunfälle auf dem Stadtgebiet Zürich
seit 2011*, were downloaded too, but they give year, month, weekday and hour without a date.
So accidents cannot be matched to fog hours, and no collision ratio was computed.

## Set before running

- **Exposure.** A fog hour has visibility under 1,000 m, a comparison hour 10 km or more, and
  hours with a precipitation code are left out on both sides.
- **Primary.** A Mantel–Haenszel-type ratio of mean hourly vehicles, fog against comparison,
  within strata of site × year × month × day type (Monday–Friday, Saturday, Sunday or holiday)
  × clock hour. The 95% interval comes from a bootstrap over dates within year and month,
  1,000 draws.
- **Checks** (400 draws each). 1. Dense fog, under 200 m. 2. Peak hours (07:00–09:59 and
  16:00–18:59) against the rest. 3. Weekdays against Saturdays, Sundays and holidays.
  4. October to February only.
- **Reading rule.** An interval below 1 means fog keeps traffic off.
- **Expectation.** 0.95–1.00.

## Primary result

| Comparison | Ratio | 95% interval | Fog site-hours | Fog dates |
|---|---:|---:|---:|---:|
| **Vehicles, fog under 1,000 m** | **1.011** | **0.994–1.027** | 359,891 | 386 |
| 1. Dense fog, under 200 m | 1.011 | 0.981–1.046 | 37,422 | 103 |
| 2a. Peak hours | 1.022 | 1.003–1.043 | 96,193 | 232 |
| 2b. Other hours | 1.002 | 0.985–1.019 | 263,698 | 366 |
| 3a. Weekdays | 1.010 | 0.991–1.029 | 241,712 | 240 |
| 3b. Saturdays, Sundays and holidays | 1.014 | 0.989–1.049 | 118,179 | 146 |
| 4. October–February | 1.009 | 0.988–1.028 | 293,682 | 285 |

Comparison site-hours: 1,292,792. By the rule set before running, fog does not keep traffic
off Zürich's streets: the interval holds 1, and the estimate is just above the expected
range. In the peak hours there was slightly more traffic in fog.

## Defects noticed

- **Fog at Kloten is not fog in the city.** The airport lies on open ground north of the
  city, where radiation fog forms more readily than over the built-up centre. Where the city
  was clear, the ratio is pulled towards 1.
- **No accident dates.** The city's accident file cannot be read against fog hours.
- **Counts, not kilometres.** A count at a fixed loop measures vehicles passing, not distance
  driven. A change of route would show as a change at some sites, in both directions.
- **One city, a Swiss one.** The British collision ratios are from other towns.
