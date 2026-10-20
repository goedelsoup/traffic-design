---
name: "Department for Transport — road safety open data (STATS19), collisions 2005–2025, against METAR visibility at 17 British airports (Iowa Environmental Mesonet ASOS archive)"
description: "Injury collisions within 25 km of 17 airports in England, Wales and Scotland, counted by clock hour, in hours whose reported visibility was under 1,000 m against hours of 10 km or more in the same station, month, day type and hour; collisions per hour in fog, set before running."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-1979-latest-published-year.csv
    description: "STATS19 collision file, 1979 to the latest published year, as read (sha256 7b80a3a8…)"
  - kind: url
    value: "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=EGLL&data=vsby&data=wxcodes&year1=2005&month1=1&day1=1&year2=2026&month2=1&day2=1&tz=Europe%2FLondon&format=onlycomma&latlon=no&missing=M&trace=T&direct=no&report_type=3&report_type=4"
    description: "Iowa Environmental Mesonet ASOS/METAR download, routine and special reports, visibility and present weather in local time; this request for London Heathrow (sha256 6e275748…), repeated with station= EGKK, EGSS, EGGW, EGBB, EGCC, EGFF, EGGD, EGGP, EGHH, EGNM, EGNT, EGNV, EGNX, EGPD, EGPF and EGPH"
  - kind: url
    value: https://mesonet.agron.iastate.edu/geojson/network/GB__ASOS.geojson
    description: "the IEM station list for the United Kingdom ASOS network as GeoJSON, read for station identifiers, names and archive start dates"
---

Department for Transport, *Road safety open data*, the collision file, the same download as
[fog or mist in STATS19](dft-stats19-1999-2025-fog.md). Visibility is from airport weather
reports (METAR and SPECI) as archived by the Iowa Environmental Mesonet, Iowa State
University, read here for the first time. It gives a fog measure that does not come from the
police officer's form, as
[ERA5 gusts did for wind](dft-stats19-2005-2025-wind-gusts-era5.md).

## What was read

- **Visibility.** 6.1 million reports from 17 airports in 2005–2025: Heathrow, Gatwick,
  Stansted, Luton, Birmingham, Manchester, Cardiff, Bristol, Liverpool, Bournemouth, Leeds
  Bradford, Newcastle, Teesside, East Midlands, Aberdeen, Glasgow and Edinburgh. Belfast was
  left out, since STATS19 covers Great Britain only. The archive gives visibility in miles,
  with 9999 m reported as 6.21. A station-hour's visibility is the lowest of its reports in
  that local clock hour, which gives 3,028,534 station-hours.
- **Collisions.** The 1,211,698 collisions of 2005–2025 with coordinates within 25 km of one
  of the airports, each given to the nearest one. They are counted by local date and the clock
  hour of `time`. The fields read were `speed_limit`, `collision_severity`,
  `weather_conditions` and `first_road_class`.
- **Calendar.** English bank holidays from the Python `holidays` package, used at every
  station.

## Set before running

Written before any count was compared:

- **Exposure.** A fog hour has lowest visibility under 1,000 m, the WMO definition of fog.
  A comparison hour has 10 km or more. Hours in between are left out. Any hour with a
  precipitation code (rain, drizzle, snow, hail, showers, thunder) in a report is left out on
  both sides.
- **Primary.** A Mantel–Haenszel rate ratio of collisions per station-hour, fog against
  comparison, within strata of station × year × month × day type (Monday–Friday, Saturday,
  Sunday or bank holiday) × clock hour. The 95% interval comes from a bootstrap over
  station-dates within station, year and month, 1,000 draws, percentile.
- **Checks** (400 draws each). 1. Dense fog, under 200 m. 2. Collisions on 60 and 70 mph
  roads, and on 20 and 30 mph roads. 3. Fatal or serious collisions. 4. The peak hours
  07:00–09:59 and 16:00–18:59 apart from the rest. 5. The share of collisions in fog hours that
  the police coded weather 7, "fog or mist".
- **Reading rule.** An interval above 1 means more collisions per hour in fog. Traffic in fog
  is not measured, so a fall in traffic would make the ratio per vehicle-mile larger than the
  ratio per hour.
- **Expectation.** All collisions 0.95–1.20; 60 and 70 mph roads 1.10–1.60.

## Primary result

49,913 fog hours and 306,315 comparison hours in strata that hold both; 11,931 and 81,643
collisions in them.

| Comparison | Rate ratio | 95% interval | Fog-hour collisions |
|---|---:|---:|---:|
| **All collisions, fog under 1,000 m** | **0.941** | **0.919–0.960** | 11,931 |
| 1. Dense fog, under 200 m | 0.958 | 0.920–0.986 | 4,547 |
| 2a. 60 and 70 mph roads | 1.048 | 1.000–1.094 | 2,324 |
| 2b. 20 and 30 mph roads | 0.913 | 0.889–0.932 | 8,052 |
| 3. Fatal or serious | 0.936 | 0.891–0.988 | 1,916 |
| 4a. Peak hours | 0.927 | 0.900–0.953 | 5,936 |
| 4b. Other hours | 0.957 | 0.926–0.982 | 5,995 |

**5. Validation.** The police coded fog or mist on 2,286 of 12,084 collisions (18.9%) in
fog hours, against 556 of 826,060 (0.07%) in hours of 10 km or more.

By the rule set before running, fog does not bring more collisions per hour. There were
about 6% fewer, below the expected range. Only on 60 and 70 mph roads was the ratio above 1,
and its interval reaches 1. The fall is largest on 20 and 30 mph roads and in the peak hours.

## Checks after the primary result

Added after the primary result, because the validation showed that fog at the airport was
often not recorded where the collision happened. They were not set before running.

| Check | Rate ratio | 95% interval | Fog-hour collisions |
|---|---:|---:|---:|
| Within 10 km of the airport | 0.930 | 0.885–0.970 | 2,603 |
| 10–25 km | 0.945 | 0.922–0.962 | 9,328 |
| Within 10 km, dense fog | 0.957 | 0.888–1.014 | 998 |
| Motorways (first road class 1) | 0.993 | 0.906–1.080 | 711 |
| 70 mph roads | 1.035 | 0.946–1.101 | 1,107 |

Police coded fog on 22.8% of collisions within 10 km in fog hours and 17.8% at 10–25 km.
Moving closer to the airport does not change the ratio.

## Defects noticed

- **Fog at the airport is not fog at the crash.** Fewer than a quarter of collisions in fog
  hours were coded fog by the police, even within 10 km. Fog is patchy, and airports often
  stand on open ground outside towns. Where it misses, the ratio is pulled towards 1.
- **Per hour, not per mile.** No traffic count is held. If fog keeps some trips off the road,
  the per-mile ratio is the per-hour one divided by the share of traffic left.
- **The lowest report of the hour.** An hour with one short patch of fog counts as a fog hour.
- **A wider net on the comparison side.** Comparison hours exclude rain but not wind, and
  clear hours in the same month and hour can differ in other ways, such as frost.
- **English holidays at Scottish and Welsh stations.**
- **"Fog or mist" in the police codes pools light mist with dense fog**, so the validation
  share is not a measure of fog under 1,000 m.
- **Station coordinates were typed in, not read from the list.** Checked afterwards against
  the IEM station list, each lies within 0.006° of latitude and 0.022° of longitude of it,
  about 1.5 km at most (Edinburgh), against a 25 km radius.
