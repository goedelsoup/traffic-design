---
name: "City of Zürich — automatic pedestrian counts (quarter-hour values), 2015–2025, weekend and weekday nights from 22:00 to 06:00"
description: "Quarter-hour pedestrian counts through the night at 82 counters, tested before running for a burst after each full hour against a steady thinning; weekend nights against Monday–Wednesday nights."
type: dataset
obtained: true
retrieved: 2026-10-16
ttl_days: 365
location:
  - kind: url
    value: https://data.stadt-zuerich.ch/dataset/ted_taz_verkehrszaehlungen_werte_fussgaenger_velo
    description: "Stadt Zürich open data, \"Daten der automatischen Fussgänger- und Velozählung – Viertelstundenwerte\"; the yearly CSVs for 2015–2025 were read, in local wall-clock time"
---

Stadt Zürich, Tiefbauamt, *Daten der automatischen Fussgänger- und Velozählung –
Viertelstundenwerte*, open data. These are the same downloads as the
[snow reading](zurich-pedestrian-counts-2015-2025-snow-days.md), made on 16 October 2026,
read again on 18 October 2026 for the shape of the night. The expectation below assumed that
most premises close at midnight unless licensed for later. Zürich's licensing rules were not
read.

## What was read

FUSS_IN plus FUSS_OUT per counter and quarter-hour. Night D runs from 22:00 on date D to
05:59 on the next day.

## Set before running

Written before any night profile was read:

- **Nights.** Weekend nights are Friday and Saturday. Weekday nights are Monday to Wednesday.
  Thursday is left out as a half-weekend.
- **Dropped:**
  - 24 December to 1 January;
  - the Street Parade Saturday;
  - nights before a public holiday;
  - 16 March 2020 to 25 June 2021, when bars and clubs were shut.
  - Also the autumn clock-change night, whose repeated hour would count twice. This was added
    for that reason while preparing the data, not after seeing results.
- **Complete nights only.** A counter-night counts only if all 32 quarter-hours are present.
- **Statistic.** For each full hour H from 23:00 to 05:00, counts were summed over
  counter-nights and R(H) computed. R(H) is the count in the half-hour after H, divided by
  the geometric mean of the half-hours before and after that.
  - A steady exponential thinning gives 1.
  - A burst of walkers just after H gives more than 1.
  - The weekend R is compared with the weekday R as a contrast.
  - 95% intervals come from a bootstrap over nights, resampling dates within year and night
    type, 1,000 draws.
- **Rule.** A pulse is called where the weekend R and the contrast both have intervals above
  1. Seven hours were tested, so a lone borderline hour would be read as chance.
- **Checks.**
  1. The quarter of counters with the highest weekend-night share of their weekly volume,
     chosen from hourly totals.
  2. A placebo with the half-hours as centres.
  3. 2015–2019 against 2021–2025.
- **Expectation.** A pulse at 00:00 on weekend nights, if anywhere.

## Primary result

82 counters, 11,604 weekend counter-nights and 17,698 weekday counter-nights.

| Hour | Weekend R | Weekday R | Contrast |
|---|---:|---:|---:|
| 23:00 | 1.055 (1.043–1.067) | 1.116 (1.101–1.130) | 0.945 (0.928–0.961) |
| 00:00 | 0.998 (0.990–1.006) | 1.041 (1.024–1.056) | 0.959 (0.944–0.974) |
| 01:00 | 1.019 (1.010–1.027) | 0.986 (0.948–1.042) | 1.034 (0.978–1.077) |
| **02:00** | **1.034 (1.025–1.045)** | 0.986 (0.963–1.011) | **1.048 (1.022–1.075)** |
| 03:00 | 0.983 (0.974–0.993) | 0.977 (0.955–0.997) | 1.006 (0.984–1.030) |
| **04:00** | **1.027 (1.016–1.040)** | 0.917 (0.893–0.939) | **1.120 (1.092–1.154)** |
| 05:00 | 0.999 (0.985–1.014) | 0.805 (0.790–0.819) | 1.241 (1.214–1.269) |

Weekend nights, share of the 22:00–05:59 total in each quarter-hour (%):

| Hour | :00 | :15 | :30 | :45 |
|---|---:|---:|---:|---:|
| 22 | 6.28 | 6.36 | 6.26 | 6.16 |
| 23 | 6.13 | 5.73 | 5.29 | 4.90 |
| 00 | 4.64 | 4.31 | 4.00 | 3.89 |
| 01 | 3.53 | 3.24 | 2.88 | 2.71 |
| 02 | 2.48 | 2.35 | 2.03 | 1.87 |
| 03 | 1.66 | 1.67 | 1.52 | 1.43 |
| 04 | 1.35 | 1.27 | 1.15 | 1.08 |
| 05 | 1.02 | 0.99 | 0.92 | 0.89 |

The rule calls a pulse at 02:00 and at 04:00. Neither is the expected one at midnight.
Every weekend R lies within 6% of 1, and the profile falls in every quarter-hour but one.

## Checks after the primary result

| Check | Called by the rule | Weekend R at 02:00 |
|---|---|---:|
| 1. Top quarter of counters (15) | 04:00, 05:00 | 1.024 (1.013–1.036) |
| 2. Placebo, half-hour centres | 00:30 | — |
| 3a. 2015–2019 (66 counters) | 02:00, 04:00 | 1.032 (1.018–1.044) |
| 3b. 2021–2025 (26 counters) | none | 1.048 (1.028–1.067) |

- **The placebo calls a pulse too.** At 00:30 the weekend R is 1.014 and the contrast 1.067.
  So the rule picks up bends in the weekday curve, not only weekend bursts.
- **The 04:00 and 05:00 contrasts come from weekday nights.** Weekday R falls to 0.92 and
  0.81 as walking starts to rise toward the morning. Weekend R at those hours is 1.00–1.04.
- **The one steady weekend excess is after 02:00.** It holds in both periods and among the
  late-night counters, at 2–5% more walkers than a steady thinning would give.

## Defects noticed

- **The counters are not at the doors.** They stand on streets, bridges and paths the city
  chose to count, mostly for cycling. A burst at a club door may spread out over 15 minutes
  before it reaches a counter. The counter list was not read.
- **Not tied to closing hours.** Which premises close when was not read, so the 02:00 excess
  is not assigned to closing.
- **Night buses and trams run to timetables.** Walkers heading for them could make bursts of
  their own.
- **Few counters after 2021.** The later period rests on 26.
