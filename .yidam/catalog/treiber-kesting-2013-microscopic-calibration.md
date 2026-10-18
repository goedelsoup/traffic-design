---
name: "Treiber & Kesting 2013 — Microscopic calibration and validation of car-following models: a systematic approach"
description: "Local maximum-likelihood and global least-squares IDM calibration compared on the Stuttgart inner-city radar-car data and an NGSIM Lankershim trajectory; finds the desired deceleration unobservable without approaching situations, proposes fixing v0 and b when the data cannot show them, and finds a 1 s sampling interval sufficient; read in full from arXiv."
type: paper
obtained: true
retrieved: 2026-10-18
location:
  - kind: identifier
    value: doi:10.1016/j.sbspro.2013.05.050
    description: published version, Procedia – Social and Behavioral Sciences 80:922–939 (2013); not fetched
  - kind: url
    value: https://arxiv.org/abs/1403.4990
    description: arXiv preprint, read in full
---

M. Treiber and A. Kesting, "Microscopic calibration and validation of car-following models – a
systematic approach." *Procedia – Social and Behavioral Sciences* 80: 922–939, 2013 (20th
ISTTT). arXiv 1403.4990.

## What was read

The whole arXiv version.

- **The data.** The xFCD sets are the Stuttgart records of
  [Kesting & Treiber 2008](kesting-treiber-2008-calibrating-car-following.md), "captured by an
  instrumented car (sampling rate 10 Hz) driven through a German inner-city street". The NGSIM
  example is "the Lankershim data set (representing a city arterial with traffic-light
  controlled intersections)".
- **Table 1, xFCD Set 3.**

  | | Local (ML) | Global (16) | Global (17) |
  |---|---|---|---|
  | v0 (m/s) | 16.9 | 16.1 | 16.1 |
  | T (s) | 1.02 | 1.27 | 1.20 |
  | s0 (m) | 1.56 | 1.44 | 1.53 |
  | a (m/s²) | 0.51 | 1.46 | 1.39 |
  | b (m/s²) | 1.47 | 0.63 | 0.65 |

- **Why a and b swap between methods.** "the desired deceleration is unobservable if the data
  contain only car-following situations rather than “approaching situations”". Set 3 has one
  approaching situation, in its first 20 s.
- **What to do about it.** "If certain situations are not included in the data, the
  corresponding parameters are unobservable and must not be calibrated. Instead, we fix them".
  For the IDM it proposes, as eq. (23), v0 = 2 max(vi) and b = −2 max(−v̇i) when the data hold
  no free-flow and no approaching situations respectively. On xFCD Set 1 the remaining fit then
  gives T = 1.02 s and s0 = 2.26 m.
- **Sampling.** "We conclude that a sampling interval of 1 s is sufficient for calibrating
  car-following models to xFC or trajectory data."
- **Method.** A global calibration on gaps is judged "more reliable and robust compared to a
  local calibration or compared to a global calibration based on speeds or accelerations".

## Defects noticed

- **The arXiv running header reads "ISTTT Procedia 00 (2018)".** The proceedings appeared in
  2013. The page numbers here are from the published record.
- **The Lankershim fit is one vehicle.** Vehicle 528 is shown as an example of a complete
  trajectory. Its fitted parameters are given in a figure, not a table.
