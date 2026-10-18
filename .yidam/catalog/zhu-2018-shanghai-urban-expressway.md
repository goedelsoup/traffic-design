---
name: "Zhu, Wang, Tarko & Fang 2018 — Modeling car-following behavior on urban expressways in Shanghai: a naturalistic driving study"
description: "Five car-following models, the IDM among them, calibrated per driver to 2,100 urban-expressway following periods from 42 drivers in the Shanghai Naturalistic Driving Study; gives the spread of IDM parameters between drivers; read in full from arXiv."
type: paper
obtained: true
retrieved: 2026-10-18
location:
  - kind: identifier
    value: doi:10.1016/j.trc.2018.06.009
    description: published version, Transportation Research Part C 93:425–445 (2018); not fetched
  - kind: url
    value: https://arxiv.org/abs/1811.06395
    description: arXiv preprint, read in full
---

M. Zhu, X. Wang, A. Tarko and S. Fang, "Modeling car-following behavior on urban expressways in
Shanghai: a naturalistic driving study." *Transportation Research Part C* 93: 425–445, 2018.

## What was read

The whole arXiv version.

- **The data.** Instrumented cars in the Shanghai Naturalistic Driving Study. "As 42 of the
  original 60 drivers accounted for 97% of the urban expressway car-following periods, only
  these 42 drivers were investigated."
- **IDM parameters across the 42 drivers** (mean, with range):

  | v0 (km/h) | T (s) | s0 (m) | a (m/s²) | b (m/s²) |
  |---|---|---|---|---|
  | 105.6 (74.0–150.0) | 0.878 (0.356–1.432) | 1.555 (0.100–3.425) | 0.842 (0.502–1.322) | 0.815 (0.118–2.362) |

- **Drivers differ.** "The average value of inter-driver spacing validation errors (31%) was
  much higher than intra-driver spacing validation errors (19%)".

## Defects noticed

- **An expressway is not a street.** Urban expressways are grade-separated, so these are the
  freeway end of urban driving. They give a bound and a between-driver spread, not a street value.
- **The v0 range reaches the 150 km/h search bound**, so for some drivers it is unidentified.
- **δ is fitted per driver** (mean 3.52, median 1.5, range 1–10), so a and b are not directly
  comparable with fits that hold δ at 4.
