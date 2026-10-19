---
name: "Kesting & Treiber 2008 — Calibrating car-following models by using trajectory data: methodological study"
description: "IDM and velocity-difference model fitted by genetic algorithm to three radar-car records from a one-lane Stuttgart city road in the 1995 afternoon peak, red-light stops included; Table 1 gives the IDM parameters per record and error measure, and Figure 4 finds that an explicit reaction time does not lower the fit error; read in full from arXiv."
type: paper
obtained: true
retrieved: 2026-10-18
location:
  - kind: identifier
    value: doi:10.3141/2088-16
    description: published version, Transportation Research Record 2088:148–156 (2008); not fetched
  - kind: url
    value: https://arxiv.org/abs/0803.4063
    description: arXiv preprint, read in full
---

A. Kesting and M. Treiber, "Calibrating car-following models by using trajectory data:
methodological study." *Transportation Research Record* 2088: 148–156, 2008. arXiv 0803.4063.

## What was read

The whole arXiv version.

- **The data.** Three records from a radar-equipped car, "recorded in 1995 during an afternoon
  peak hour on a fairly straight one-lane road in Stuttgart". The "datasets show complex
  situations of daily city traffic with several acceleration and deceleration periods including
  standstills due to traffic lights".
- **Method.** Global fit of the simulated gap to the measured one, by a genetic algorithm, under
  three error measures: relative (Frel), absolute (Fabs) and mixed (Fmix). The IDM's δ is 4.
- **Table 1, the IDM.** Each cell gives Frel / Fmix / Fabs.

  | | Dataset 1 | Dataset 2 | Dataset 3 |
  |---|---|---|---|
  | Error (%) | 24.0 / 20.7 / 20.7 | 28.7 / 26.2 / 25.6 | 18.0 / 13.0 / 11.2 |
  | v0 (m/s) | 70.0 / 69.9 / 70.0 | 69.8 / 69.9 / 69.9 | 16.1 / 16.1 / 16.4 |
  | T (s) | 1.07 / 1.12 / 1.03 | 1.51 / 1.43 / 1.26 | 1.30 / 1.30 / 1.39 |
  | s0 (m) | 2.41 / 2.33 / 2.56 | 2.63 / 2.82 / 3.40 | 1.61 / 1.52 / 1.04 |
  | a (m/s²) | 1.00 / 1.23 / 1.40 | 0.956 / 0.977 / 1.06 | 1.58 / 1.56 / 1.52 |
  | b (m/s²) | 3.21 / 3.20 / 3.73 | 0.910 / 0.994 / 1.11 | 0.756 / 0.633 / 0.614 |

  In datasets 1 and 2, v0 sits at the 70 m/s upper bound of the search.
- **Standstill gaps.** In dataset 3, "The driver stops three times because of red traffic
  lights. The bumper-to-bumper distances are sstop,1 = 1.39 m, sstop,2 = 1.42 m and
  sstop,3 = 1.64 m."

- **An explicit reaction time (the section "Consideration of an Explicit Reaction Time").** A
  reaction time Tr is added "by evaluating the right-hand side at a previous time t − Tr", with
  linear interpolation between steps (Eq. 14) and the empirical data as initial conditions.
  Tr is varied from 0 to 1.8 s "while keeping the other parameters at their optimal values as
  listed in Table 1 for the mixed error measure" (Figure 4). "Interestingly, an additional
  reaction time Tr does not decrease the fit errors. Moreover, for small reaction times, there
  is no influence at all while values larger than a critical reaction time cause collisions".
  For the IDM that critical value "is smaller but of the order of the calibrated time gap
  parameters for the three sets."
- **Their reading.** "the negligible influence of the reaction time as an explanatory variable
  can be interpreted in the way that the human drivers are able to compensate for their
  considerable reaction time (which is about 1 s [16]) by anticipation due to their driving
  experience." The conclusion adds that "it would be interesting to check if a negative
  “reaction” (or rather “anticipation”) time decreases the calibration errors", and that
  "multi-leader anticipation requires trajectory data because the data recording using radar
  sensors of single “floating” cars is limited to the immediate predecessor".

## Defects noticed

- **Three drivers, one road, one hour.** The records are three, from 1995. Whether they are three
  drivers or one is not stated in what was read.
- **v0 is unidentified in two of three records.** It runs to the search bound, so those records
  never show free driving long enough to fix it. Their other parameters are fitted with v0
  effectively infinite.
- **The reaction time is not refitted.** Figure 4 varies Tr with the other four parameters held
  at their delay-free optimum, so a delay that the other parameters could absorb is not tested.
  The critical reaction times are read only from the figure, not stated in the text.
