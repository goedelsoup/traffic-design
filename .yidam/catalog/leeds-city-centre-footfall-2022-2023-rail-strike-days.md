---
name: "Leeds City Council — Leeds city centre footfall data (hourly camera counts), June 2022–February 2023, on national rail strike days"
description: "Daily footfall at the 8 current Leeds city-centre counters on the 16 RMT national rail strike days of 2022–2023, against the same weekday one and two weeks either side; a planned stoppage of rail with buses running, set before running, with day type, hours, ASLEF-only days and the day after as checks."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://datamillnorth.org/dataset/leeds-city-centre-footfall-data
    description: "Data Mill North, Leeds City Council, \"Leeds city centre footfall data\"; the same 579 CSV files as the clock-change reading"
  - kind: url
    value: https://ckan.publishing.service.gov.uk/api/3/action/package_show?id=leeds-city-centre-footfall-data
    description: "the dataset's resource list as read from the government CKAN mirror, 582 resources (sha256 of the listing e2fea011…; of the 579 CSVs concatenated in name order 8d08e23f…)"
  - kind: url
    value: "https://en.wikipedia.org/w/index.php?title=2022%E2%80%932024_United_Kingdom_railway_strikes&oldid=1377487652"
    description: "Wikipedia, \"2022–2024 United Kingdom railway strikes\", revision 1377487652 of 29 September 2026, the source of the strike dates; wikitext read through the parse API (sha256 f660335d…)"
---

Leeds City Council, *Leeds city centre footfall data*, open data on Data Mill North,
published under the Open Government Licence, read a seventh time. The
[clock-change reading](leeds-city-centre-footfall-2008-2025-clock-change.md) describes the
files. The strike dates are from Wikipedia's article on the 2022–2024 railway strikes, read
before any count.

## What was read

- **Counts.** Daily totals per counter, the sum of the hourly in and out counts, at the 8
  current names, May 2022 to April 2023. A day is complete with all 24 hours present and a
  total above zero. Days with no counts are absent from the files, not present as zeros.
- **Strike dates.** The article's tables of strike action, 133 dates in 2022–2024 parsed
  from its `Start date` and `End date` templates. The RMT national strike days of the Network
  Rail dispute, which the article ties to Network Rail and the train operators, are the 16
  dates listed below. ASLEF drivers' strikes are listed apart.
- **Calendar.** English bank holidays from the Python `holidays` package. ERA5 snow depth at
  the Leeds grid point, as in the [snow reading](leeds-city-centre-footfall-2008-2026-snow-days.md),
  was read only after the primary result.

## Set before running

Written after the dates were read and before any count was read.

- **Exposure.** The RMT national strike days 21, 23 and 25 June, 27 July, 18 and 20 August,
  1 and 8 October, 13, 14, 16 and 17 December 2022, and 3, 4, 6 and 7 January 2023. The
  Network Rail strike of 24–27 December falls in the holiday and is left out.
- **Controls.** For each strike day, the same weekday 7 and 14 days before and after, if it
  is not a strike or action day of any union in the tables, not the day after one, not a bank
  holiday, and not in 22 December–6 January.
- **Estimator.** A Mantel–Haenszel rate ratio over counter × strike-date strata, each strike
  day against its own controls. A 95% interval by bootstrap over strike dates, 1,000 draws.
- **Checks** (400 draws each). 1. Weekdays and Saturdays apart. 2. The hours 07:00–09:59 and
  11:00–16:59 as their own totals. 3. The ASLEF-only days 5 October and 26 November 2022 and
  5 January, 1 February and 3 February 2023. 4. The day after a strike day. 5. Each strike
  date alone.
- **Reading rule.** An interval below 1 means walking on the retail core falls on a planned
  rail strike.
- **Expectation.** Weekdays 0.80–0.95, with the morning hours falling most.

## Primary result

| RMT national strike days | Ratio | 95% interval | Dates | Counter-days | Control days |
|---|---:|---:|---:|---:|---:|
| **All** | **0.895** | **0.856–0.932** | 16 | 128 | 344 |

On the strike days the retail core carried about nine-tenths of its walkers. By the rule set
before running, walking falls on a planned rail strike.

| Check | Ratio | 95% interval | Dates |
|---|---:|---:|---:|
| 1a. Weekdays | 0.869 | 0.820–0.913 | 10 |
| 1b. Saturdays | 0.924 | 0.870–0.977 | 6 |
| 2a. 07:00–09:59 | 0.865 | 0.834–0.898 | 16 |
| 2b. 11:00–16:59 | 0.898 | 0.860–0.933 | 16 |
| 3. ASLEF-only days | 0.888 | 0.820–0.941 | 5 |
| 4. The day after a strike | 0.992 | 0.942–1.034 | 5 |

Weekdays fell within the expected range, and the morning fell most, as expected. The fall
did not carry into the next day.

**5. By date:** 21 June 0.883, 23 June 0.872, 25 June (Sat) 0.962, 27 July 0.972, 18 August
0.929, 20 August (Sat) 0.884, 1 October (Sat) 0.979, 8 October (Sat) 1.013, 13 December
0.880, 14 December 0.801, 16 December 0.989, 17 December (Sat) 0.831, 3 January 0.785,
4 January 0.747, 6 January 0.831, 7 January (Sat) 0.836.

## Checks after the primary result

Added after the primary result, because the by-date ratios were lower in December and
January. They were not set before running.

| Check | Ratio | 95% interval | Dates |
|---|---:|---:|---:|
| June–October 2022 strikes | 0.942 | 0.906–0.971 | 8 |
| June–October 2022 weekdays | 0.914 | 0.877–0.950 | 4 |
| December–January strikes, controls in the same month | 0.861 | 0.828–0.912 | 8 |
| Strike dates without snow lying, controls without snow | 0.903 | 0.856–0.943 | 13 |
| December–January without snow, same-month controls | 0.863 | 0.830–0.909 | 5 |

ERA5 had 1 cm of snow lying at Leeds on 14–17 December 2022. Leaving those days out, as
strike days and as controls, does not change the winter fall. The winter strikes cut walking
by about a seventh and the summer and autumn ones by about a sixteenth.

## Defects noticed

- **The dates are from an encyclopedia.** Wikipedia cites the unions and the press, but the
  dates were not checked against RMT or Network Rail notices.
- **A national strike is not a full stoppage in Leeds.** The article reports about 20% of
  normal train services running on the June days and on 18 August, and "one in five trains"
  on 27 July. Buses ran. The data hold no service levels for Leeds.
- **A Test match in Leeds.** The article notes that the third day of action, 25 June,
  coincided with a Test match in Leeds, and that TransPennine Express urged people not to
  travel there by train. A match day could raise or lower the retail core's count.
- **Winter differs from summer, and the reason is not in the data.** The December and
  January strikes came closer together, with more days lost in a row, and near the
  pre-Christmas weeks. The January strikes' controls 14 days before fall on 20–21 December,
  in the season's busy weeks. Their ratio against same-month controls is close to the
  overall one, but those controls are few.
- **The day before a strike was not excluded** from the controls. People who moved a trip
  forward would raise those controls and pull the ratio down.
- **Shopping streets only**, in one city, over eight months.
