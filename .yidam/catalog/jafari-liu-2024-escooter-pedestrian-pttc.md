---
name: "Jafari & Liu 2024 — Projected time-to-collision between e-scooters and pedestrians on marked sidewalk widths"
description: "Motion-capture trials in a university hallway in Tainan, with novice riders capped at 5 m/s, in which an e-scooter met or overtook pedestrians within lines marked 1.3–3.0 m apart. The minimum projected time-to-collision was lowest at 1.6 m (mean 0.32 s) rather than 1.3 m (0.37 s), rose to 0.53 s at 3.0 m facing and 1.26 s overtaking, and pedestrians' reported discomfort tracked it when facing (R² 0.82) but not when overtaken."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC11228023
    description: Europe PMC full text (PMC11228023), read in full via the fullTextXML endpoint
  - kind: url
    value: https://doi.org/10.1038/s41467-024-50049-x
    description: publisher DOI
---

A. Jafari and Y.-C. Liu, "Pedestrians' safety using projected time-to-collision to electric
scooters." *Nature Communications* 15(1) (2024) 5701, published online 7 July 2024. Authors,
title, journal, volume, issue, article number and date are from Crossref. The full text has
no page numbers, so it is cited by section and table.

## What was read

The whole article, tables and figure captions. Figures, the Supplementary Tables, the Source
Data and the peer review file were not seen.

- **Metric.** Projected time-to-collision is distance divided by the approach rate along the
  line of sight, PTTC = ‖p‖² / |p·v| (Methods, Eq. 2); Tp is its minimum over a trial.
  "Tp happens before the agents pass each other, and it is bilateral" (Methods).
- **Zones.** From a cited median e-scooter response time of 0.75 s (quartiles 0.55 and
  0.95 s), the authors shade overtaking Tp below 0.55 s as danger and above 0.95 s as safe,
  and for facing encounters lower the limits to 0.4 and 0.7 s; "they ... are not verified
  limits" (Results).
- **Design.** A 6 m × 50 m hallway at National Cheng Kung University, October 2021 to
  January 2022; widths were "coloured lines marked on the ground"; 24 infrared cameras at
  120 Hz (Methods). Settings: A facing, 3.0 m, 100 trials; B overtaking, 3.0 m, 100; C facing
  at 1.3/1.6/2.0/2.4 m, 240; D e-scooter facing e-scooter at 1.3/2.0/3.0 m, 90; E an
  e-scooter through five pedestrians at 2.0 and 3.0 m, 20 (Table 2). Participants were
  20–35-year-old students, "novice e-scooter riders", three of ten female; the scooter's
  top speed was capped at 5 m/s and all were told to move "at a comfortable speed" (Methods).
- **Results by width (Table 3, mean Tp).** Facing a pedestrian: 0.37 s at 1.3 m, 0.32 s at
  1.6 m, 0.42 s at 2.0 m, 0.49 s at 2.4 m, 0.53 s at 3.0 m. Overtaking at 3.0 m: 1.26 s.
  E-scooter facing e-scooter: 0.25, 0.29 and 0.24 s at 1.3, 2.0 and 3.0 m. Mean relative
  velocity facing a pedestrian ran from 4.66 m/s (1.3 m) to 5.93 m/s (1.6 m); overtaking it
  was 2.18 m/s. "The most severe case occurs at 1.6 m rather than 1.3 m ... the riders
  significantly reduce velocity on such a narrow sidewalk"; "the statistically insignificant
  difference between widths of 2.4 and 3.0 m hints that ... broader sidewalks are not
  necessarily safer" (Results).
- **Crowd trials.** With five pedestrians, Tp did not differ significantly between 2.0 and
  3.0 m, "the pedestrian density is so high that the difference in width does not matter
  anymore"; at 2.0 m the e-scooter "moved more dangerously during the isolated trials than
  during the crowd trials" (Results).
- **Discomfort.** On a 0–6 scale (0 comfortable … 6 collision), facing discomfort fits
  y = 33.9 e^(−6.50 Tp) with R² 0.82 (isolated) and 0.65 (crowd); overtaking fits have
  R² ≤ 0.29 isolated and negative in crowd trials (Table 1). Mean discomfort at 3.0 m was
  1.47 facing and 1.57 overtaken, p = 0.57 (Results).
- **Rider limits.** "Most users hesitate to move slower than ~2 m/s (absolute observed
  minimum of 1.4 m/s) because maintaining the balance takes too much effort" (Limitations).

## Defects noticed

- **Columns mislabelled.** Table 3's "lateral velocity" nearly equals the relative velocity in
  every row (e.g. 5.02 against 5.10 m/s in setting A, 8.95 m/s in setting D at 2.0 m), so it
  cannot be a sideways speed at passing; the Limitations then reason about a 9.55 m/s
  "lateral velocity" as two scooters' closing speed.
- **Notches are not a t-test.** Non-overlapping notched-box-plot medians are said to differ
  "based on a two-sample t-test" (Results).
- **"Danger zone" below 2.0 m** is the authors' own unvalidated shading; on it, 2.0 m
  (0.42 s) and 3.0 m (0.53 s) facing both sit in the alarm band, not the safe one.
- **Painted lines, not kerbs or walls**, which the authors expect lowered Tp; novice riders;
  a 5 m/s cap; repeated trials with role swaps; ten participants in total.
- **Crowd data not tabulated** ("the unsorted collected data may be misleading"), and only
  20 crowd trials.
- **Tp is a near-miss surrogate.** No contact occurred, and the authors call a minimum PTTC a
  sufficient, not necessary, condition for safety (Discussion).
