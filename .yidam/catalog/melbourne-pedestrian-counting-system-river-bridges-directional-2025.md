---
name: "City of Melbourne — Pedestrian Counting System (counts per hour), directional counts on the Yarra bridges, March–May 2025"
description: "Hourly pedestrian counts by direction at Princes Bridge, Sandridge Bridge, Webb Bridge, St Kilda Road–Alexandra Gardens and Queens Bridge (Enterprize Park), 1 March to 31 May 2025, summarised locally into mean daily and hourly counts by direction on days complete at all three footbridge sensors, to see whether the southbound excess at Princes Bridge returns over another bridge."
type: dataset
obtained: true
retrieved: 2026-10-03
ttl_days: 365
location:
  - kind: url
    value: "https://data.melbourne.vic.gov.au/api/explore/v2.1/catalog/datasets/pedestrian-counting-system-monthly-counts-per-hour/exports/csv?select=location_id,sensing_date,hourday,direction_1,direction_2,pedestriancount&where=location_id in (5,8,14,29,138) and sensing_date>=date'2025-03-01' and sensing_date<=date'2025-05-31'&delimiter=;"
    description: CSV export as downloaded (query parameters URL-encoded in the request); 9,842 data rows
  - kind: url
    value: https://data.melbourne.vic.gov.au/explore/dataset/pedestrian-counting-system-sensor-locations/
    description: sensor locations dataset, exported as CSV and used to name locations and their directions
---

City of Melbourne, *Pedestrian Counting System (counts per hour)*, the same open dataset as
the [Princes Bridge and Southern Cross directional extract](melbourne-pedestrian-counting-system-directional-commuter-flow-2025.md),
over the same three months. That entry read location 5; this one adds the other counted
river crossings near it.

## What was read

- **Sensor locations** (sensor locations dataset, as exported 2026-10-03). Location 5
  "Princes Bridge", sensor PriNW_T, `direction_1` "North", `direction_2` "South". Location 14
  "Sandridge Bridge", sensor SanBri_T, North and South; its note reads "Sensor relocated to
  sensor ID 25 on 2/10/2019". Location 8 "Webb Bridge", sensor WebBN_T, North and South.
  Location 29 "St Kilda Rd-Alexandra Gardens", sensor AG_T, North and South. Location 138
  "COM Pole 1671 - Enterprize Park, Queens Bridge", East and West.
- **Extract**: 9,842 rows. Location 5 and 29 have all 24 hours on all 92 days. Location 14 has
  75 complete days; its gaps are runs of daytime hours in May. Location 8 has 11 complete
  days; its missing hours are almost all between 00:00 and 05:00. Location 138 has no complete
  day.

## Local summary

Computed here; every figure is a mean of counts, so the corpus tags it [inference]. The
dataset appears to omit an hour with no count, so missing hours from 00:00 to 05:00 are taken
as zero. A day is used only when 06:00–23:00 are all present at Princes, Sandridge and Webb.
That leaves 32 Tuesdays to Thursdays, 72 days of any kind and 22 weekend days. Location 138
had no usable day and is not used.

**Mean daily count, Tuesday–Thursday (32 days).**

| Sensor | North | South | North minus south |
|---|---:|---:|---:|
| Princes Bridge (5) | 10,469 | 12,655 | −2,186 |
| Sandridge Bridge (14) | 6,278 | 3,039 | +3,239 |
| Webb Bridge (8) | 2,470 | 3,186 | −716 |
| Three bridges | 19,217 | 18,880 | +337 |
| St Kilda Rd (29), 39 days | 4,352 | 4,973 | −621 |

On all 72 days the three bridges carried 21,440 north and 20,398 south. On 22 weekend days
they carried 25,130 north and 22,691 south.

**Hour by hour, Tuesday–Thursday (32 days).** Princes Bridge southbound minus northbound, and
Sandridge Bridge northbound minus southbound, mean per hour:

| Hour | 06 | 07 | 08 | 09 | 10 | 12 | 14 | 15 | 16 | 17 | 18 | 19 | 21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Princes, south excess | 164 | 245 | 538 | 464 | 411 | 151 | 1 | −134 | −349 | −169 | 227 | 261 | −148 |
| Sandridge, north excess | −44 | −33 | −305 | −54 | 97 | 180 | 239 | 308 | 546 | 816 | 375 | 205 | 154 |

In the hour from 08:00 Sandridge carried 298 north and 603 south; from 17:00, 1,028 north
and 212 south. The day's Princes southbound excess and Sandridge northbound excess
correlate across the 32 days at r = 0.59.

## Defects noticed

- **Not the same people.** The counts do not follow anyone, so a walker who goes south on one
  bridge and north on another cannot be told from two different walkers.
- **One footway at Princes?** The sensor name PriNW_T suggests the north-west end, and
  possibly one footway. Whether it counts both footways of the bridge is not stated.
- **Other crossings not counted.** Queens Bridge (138) has no complete day, and Evan Walker
  Bridge, the road bridges further west and the trains are not in this extract.
- **Missing hours read as zero.** At Webb Bridge 79 night hours on the 32 days were absent and
  counted as zero.
- **Sandridge relocation note.** The sensor list's note on location 14 says it was relocated
  to sensor ID 25 in 2019, yet location 14 still reports in 2025; what the note means is not
  explained.
- **One autumn.** As in the earlier extract.
