---
name: "City of Zürich — automatic pedestrian and cycle counts (quarter-hour values), 2015–2025, by hour across the autumn and spring clock changes"
description: "Weekday pedestrian counts in the hour that turns dark at the autumn clock change, against hours that stay light and hours that stay dark, over 11 changes; a ratio of ratios set before running, with the spring change as its mirror."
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
read again on 18 October 2026 for a different question. Switzerland changes its clocks on the
same weekends as Great Britain, the last Sundays of March and October.

## What was read

- **Counts.** FUSS_IN plus FUSS_OUT, and VELO_IN plus VELO_OUT, per counter and quarter-hour,
  for 15 days either side of each change, 2015–2025. Timestamps are local wall-clock time.
  The autumn night has three repeated quarter-hours at 02:00, and the spring night has none.
  This was checked.
- **The sun.** The hours were chosen from the solar elevation at Zürich (47.38° N, 8.54° E)
  at the centre of each hour, computed before any count was read.
  - Autumn, 18:00–18:59: about −1.5° on the weekdays before the change, civil light; about
    −13° after, dark.
  - Autumn, 17:00–17:59: about +8° before and −3° after. The sun sets, but the hour stays in
    civil twilight.
  - Spring, 19:00–19:59: about −8° before and +3.5° after.

## Set before running

Written before any count was read:

- **Units.** Weekday counter-hours, with public holidays dropped. An hour counts only with
  all four quarter-hours present. A counter-year enters only if every switch and control hour
  is complete on every day of both windows.
- **Windows.** The 5 weekdays before the change against the 5 after. The autumn week before
  always falls in ISO week 43, after Zürich's autumn school holidays.
- **Primary.** A Mantel–Haenszel ratio of ratios over counter × year strata: (switch hour
  after ÷ before) ÷ (control hours after ÷ before). It was computed once against hours that
  stay light, 15:00–16:59, and once against hours that stay dark, 19:00–21:59. The 95%
  interval comes from a bootstrap over dates, resampling weekdays within each year and
  window, 1,000 draws, percentile.
- **Checks.**
  1. 5 weekdays before against 10 after.
  2. 10 against 10, whose earlier week can fall in school holidays.
  3. Bicycles by the same design.
  4. The 17:00 hour.
  5. The spring change, at 19:00, against 16:00–17:59 and 21:00–21:59.
  6. The ratio for each year.
- **Expectation, from Melbourne.** 0.80–0.90 against light, about 1 against dark.

## Primary result

45 pedestrian counters, 130 counter-years and 11 changes. 192,217 walkers were counted in the
switch hour in the 5 weekdays before.

| Comparison | Ratio of ratios | 95% interval |
|---|---:|---:|
| **18:00 hour, against hours that stay light** | **0.894** | **0.854–0.940** |
| **18:00 hour, against hours that stay dark** | **0.935** | **0.903–0.972** |
| 5 before, 10 after: light / dark | 0.895 / 0.921 | 0.865–0.932 / 0.891–0.952 |
| 10 before, 10 after: light / dark | 0.891 / 0.927 | 0.863–0.920 / 0.902–0.952 |
| Bicycles: light / dark | 0.921 / 0.986 | 0.868–0.972 / 0.958–1.013 |
| 17:00 hour: light / dark | 0.958 / 0.996 | 0.930–0.993 / 0.954–1.040 |
| Light controls against dark controls, no switch | 1.036 | 0.985–1.081 |
| Spring 19:00, dark to light: light / dark | 1.149 / 1.028 | 1.114–1.184 / 0.966–1.089 |

Checks used 400 bootstrap draws each.

The hour that turns dark lost about 6–11% of its walkers, against either control. That is
within Melbourne's range, at its smaller end, and the interval is narrower. The result held
across the three windows. The hour where the sun sets but civil twilight remains changed by
at most 4%. In spring, the hour that turns light gained 15% against light hours, and nothing
measurable against the dark hour.

## Checks after the primary result

- **By year**, against light: 2015 0.92, 2016 0.81, 2017 0.83, 2018 0.94, 2019 0.95,
  2020 0.90, 2021 1.00, 2022 0.87, 2023 0.97, 2024 0.78, 2025 0.51. Against dark, 2015–2024 run
  0.88–1.00 and 2025 0.43.
- **2025 is one counter.** It had 440 walkers in the switch hour before the change. 2023 and
  2024 have 3 counters each. 2015–2022 have 12–19 counters each and carry nearly all the
  weight.
- **Leaving out each year in turn** gives 0.883–0.909 against light and 0.928–0.941 against
  dark. Without 2025, the results are 0.895 and 0.937.

## Defects noticed

- **The two controls drift apart** over the change, by 1.036 (0.985–1.081). So which
  hours count as unchanged moves the estimate by a few points. Both controls put it below 1.
- **Few counters in recent years.** A counter-year needed every hour complete on every day,
  which few met after 2022. The counter list and siting were not read.
- **Counts past a point, not trips.** A walker who shifts a trip from 18:30 to 17:30 shows
  as a loss in one hour and a gain in another. The 17:00 hour, nearly unchanged, limits how
  much of that there can be.
- **One city, and not Britain.** Zürich's sunset at the change is about 25 minutes later by
  the clock than London's. So its switch hour is 18:00, where Britain's is 17:00.
