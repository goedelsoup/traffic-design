---
name: "Schrader, Karnik, Hainen & Bittle 2024 — Calibrating car-following models on a signalized urban corridor from roadside radar"
description: "IDM, Krauss and W99 calibrated in SUMO to 2,397 leader–follower pairs from roadside radar on a 1.5 km, three-signal, 50 mph arterial in Tuscaloosa, Alabama; Table 3 gives the distribution of each IDM parameter; read in full, open access."
type: paper
obtained: true
retrieved: 2026-10-18
location:
  - kind: identifier
    value: doi:10.52825/scp.v5i.1127
    description: SUMO Conference Proceedings 5:209–233 (2024), CC BY 3.0 DE
  - kind: url
    value: https://www.tib-op.org/ojs/index.php/scp/article/view/1127
    description: article page with the PDF, read in full
---

M. Schrader, H. Karnik, A. Hainen and J. Bittle, SUMO Conference Proceedings 5: 209–233, 2024.

## What was read

The whole paper.

- **The data.** Trajectories "from a 1.5 km signalized urban corridor, captured by roadside
  radars", a four-lane divided state highway in Tuscaloosa with three signals. After filtering,
  2,397 trajectory pairs. "The speed limit within the simulation was set at 22.35 meters per
  second to match the real-world speed limit of 50 miles per hour."
- **Table 3, the IDM.** SUMO names, with T as tau and s0 as minGap.

  | Parameter | µ | σ | P10 | P50 | P95 |
  |---|---|---|---|---|---|
  | accel, a (m/s²) | 2.63 | 1.27 | 1.13 | 2.45 | 5.04 |
  | decel, b (m/s²) | 2.73 | 1.86 | 0.56 | 2.41 | 6.35 |
  | delta, δ | 4.75 | 2.54 | 1.44 | 4.57 | 9.21 |
  | minGap, s0 (m) | 4.12 | 2.34 | 1.05 | 3.97 | 8.60 |
  | speedFactor | 1.27 | 0.27 | 0.89 | 1.26 | 1.71 |
  | tau, T (s) | 1.87 | 1.07 | 0.67 | 1.69 | 4.01 |

  These are for the NRMSE(s, v, a) target. A speedFactor of 1.26 on 22.35 m/s is a desired
  speed of about 28 m/s, about 101 km/h. [inference]

## Defects noticed

- **The minimum gap may be inflated by the sensor.** The authors note that "the radar’s vehicle
  length output, which is directly relevant to minGap, has been found to contain significant
  errors", and the calibration may compensate.
- **δ is fitted too.** With δ free, a, b and T trade against it, so the values are not directly
  comparable with fits that hold δ at 4.
- **A 50 mph road** is faster than the 30–50 km/h street the question asks about.
