---
name: "National Highways — WebTRIS traffic flow data, MIDAS 15-minute reports at 30 English motorway sites near airports, 2016–2025, queue flow after breakdown in rain and on a wet road after rain"
description: "Breakdown events found in the 15-minute speeds, and the mean flow while each queue lasted, in airport hours of rain and in dry hours within two hours of rain, each against fully dry hours at the same site and half-year; whether rain and the wet surface lower the flow a queue discharges, set before running, with pre-breakdown flow, the capacity drop and queue speed as checks."
type: dataset
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: url
    value: "https://webtris.nationalhighways.co.uk/api/v1.0/reports/Daily?sites=1733&start_date=01012016&end_date=31122016&page=1&page_size=40000"
    description: "the daily 15-minute reports of the fog reading, the same 298 non-empty responses (sha256 c9990fc2…)"
  - kind: url
    value: "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=EGLL&data=vsby&data=wxcodes&year1=2005&month1=1&day1=1&year2=2026&month2=1&day2=1&tz=Europe%2FLondon&format=onlycomma&latlon=no&missing=M&trace=T&direct=no&report_type=3&report_type=4"
    description: "Iowa Environmental Mesonet METAR visibility and present weather, the files of the airport-visibility reading of STATS19, here for EGLL, EGKK, EGSS, EGGW, EGBB, EGCC, EGGD, EGGP, EGNM and EGNX"
---

National Highways, *WebTRIS*, read a sixth time. The
[wet-road reading](national-highways-webtris-2016-2025-motorway-flow-in-rain-and-on-a-wet-road.md)
split rain's loss of high flows between falling rain and the wet road, but on a flow
percentile, which mixes capacity with demand. It left the split at a measured queue
discharge open. This reading finds the queues. In a standing queue, the flow past a detector
inside it is set by the rate at which the queue's head discharges, as long as no junction lies
between the two.

## What was read

- **Quarter-hours.** 15-minute rows with both `Total Volume` and `Avg mph`, on weekdays that
  are not English bank holidays, ending 06:15–20:00 local: 2,501,385 at 55 sites. Each
  quarter-hour was placed in the airport hour in which it starts.
- **Sites.** The 30 sites the wet-road reading kept by its breakdown rule, at least 2% of dry
  quarter-hours below 40 mph. The list was fixed by that reading.
- **Weather.** The conditions of the wet-road reading, unchanged. **Rain**: RA or DZ in the
  hour, with visibility of 1,000 m or more. **Wet, not raining**: no precipitation code,
  visibility of 5 km or more, and rain in one of the two hours before. **Dry**: no
  precipitation in the hour or the six before. Snow, sleet or hail within six hours left out.

## Set before running

- **Breakdown event.** A quarter-hour below 40 mph, after two quarter-hours at 50 mph or
  more, with the four quarter-hours before it present. The event's condition is that of the
  airport hour holding it. A site's next event cannot start until the last queue has ended.
- **Queue flow.** The mean volume of the quarter-hours after the breakdown, while speed stays
  below 40 mph, ending at the first quarter-hour at 40 mph or more, at a gap, or after eight.
  At least two are needed.
- **Pre-breakdown flow.** The highest volume among the four quarter-hours before the
  breakdown.
- **Measure.** For each site and half-year (April–September, October–March), the median
  queue flow in a condition ÷ the median dry. A stratum is kept with at least 5 events in the
  condition and 10 dry. A site's ratio is the geometric mean over its kept strata, weighted
  by the condition's events.
- **Primary.** The median site ratio for rain and for wet, each with a 95% interval by
  bootstrap over sites, 1,000 draws. The wet road's share of the rain loss is
  (1 − wet) ÷ (1 − rain), with the same draws.
- **Checks**, 400 draws: 1. pre-breakdown flow, the same ratio; 2. the capacity drop, queue
  flow ÷ pre-breakdown flow, the median per site in each condition; 3. mean speed in the
  queue, as a difference from dry; 4. only events whose queue stays in hours of the same
  condition; 5. heavy rain, codes with +RA, +SHRA or +DZ, at least 3 events a stratum.
- **Reading rule.** A rain interval below 1 means rain lowers queue discharge. A wet
  interval below 1 means the wet road lowers it alone.
- **Expectation.** Rain 0.93–0.99, wet 0.96–1.00, share 0.2–0.7. Dry capacity drop
  0.80–0.95.

## Primary result

The 30 sites gave 4,449 events: 3,066 dry, 1,072 in rain, 17 of them heavy, and 311 wet
without rain. Eleven sites had strata that met both thresholds for rain and for wet. They
held 2,411 dry events, 864 in rain and 265 wet.

| Queue flow against dry | Median | 95% interval | Sites |
|---|---:|---:|---:|
| **Rain** | **0.973** | **0.945–0.985** | 11 |
| **Wet, not raining** | **1.001** | **0.974–1.045** | 11 |
| **Wet road's share of the rain loss** | **−0.05** | **−1.64 to 1.19** | |

By the rule set before running, rain lowers the flow out of a queue, by about 2.7%. The wet
road alone shows no fall, and its interval allows a loss of up to about 2.6% or a gain of 4.5%.
The share is not estimated: the wet figure is too close to 1 against a rain loss this small.
Rain lies within the expected range, and the wet figure just above it.

| Check | Rain | Wet, not raining | Dry | Sites |
|---|---:|---:|---:|---:|
| 1. Pre-breakdown flow ÷ dry | 0.951 (0.933–0.966) | 0.985 (0.972–1.009) | | 11 |
| 2. Capacity drop, queue ÷ pre-breakdown | 0.870 (0.836–0.885) | 0.886 (0.866–0.902) | 0.852 (0.811–0.878) | 11 |
| 3. Queue speed, mph from dry | −1.08 (−1.80 to +0.26) | +0.00 (−1.20 to +1.43) | | 11 |
| 4. Queue in one condition throughout | 0.962 (0.941–0.983) | 1.022 (0.962–1.070) | | 6 |
| 5. Heavy rain | 0.867 | | | 1 |

Flow just before breakdown fell more in rain than the queue's flow did, about 5% against
about 3%. So the drop from the pre-breakdown flow to the queue was smaller in rain. In dry
weather the queue carried about 85% of the highest pre-breakdown quarter-hour. Heavy rain met
its threshold at one site only, and gives no estimate.

## Checks after the primary result

Added after the primary result, because only 11 of the 30 sites met the thresholds. They were
not set before running.

| Check | Rain | Wet, not raining | Sites |
|---|---:|---:|---:|
| At least 3 events a stratum | 0.976 (0.948–1.019) | 0.994 (0.974–1.032) | 20 |
| Rain alone, at every site meeting the rain thresholds | 0.981 (0.959–1.027) | | 22 |

At more sites the rain figure stays near 0.98, but its interval spans 1. The rain loss at
the queue is therefore small and rests on the eleven sites with most events.

## Defects noticed

- **Where the bottleneck lies is not known.** The flow past a detector inside a queue equals
  the discharge at the head only if no slip road lies between the two. Most sites are near
  junctions, so some of each queue's flow may enter or leave between the detector and the
  head.
- **A breakdown at the detector may be a wave.** A drop below 40 mph can be a stop-and-go
  wave passing, not a standing queue. Waves discharge less than standing queues, and the two
  were not told apart.
- **The pre-breakdown flow is a maximum of four.** The highest of four noisy quarter-hours
  is biased upward, so the capacity drop here is larger than a mean would give.
- **Few wet events.** 311 events at 30 sites, and 265 at the 11 sites kept. The wet interval
  is about twice as wide as in the percentile reading.
- **The weather defects of the wet-road reading hold.** Airport weather is not motorway
  weather; a wet road is inferred from recent rain; an hourly condition is set against
  quarter-hours.
- **Lane closures and incidents** cause many breakdowns and are not in the data. A queue
  behind a closed lane discharges through fewer lanes, whatever the weather.
