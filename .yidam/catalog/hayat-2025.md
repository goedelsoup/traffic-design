---
name: Hayat et al. 2025 — one automated vehicle dissipating stop-and-go waves on I-24
description: "IEEE Control Systems 45(1):95–110; a single model-based controlled car in one lane of a four-lane freeway at rush hour halved speed variance behind it; arXiv v1 read in full."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/2310.18151
    description: arXiv preprint v1, 27 October 2023 (read in full)
  - kind: url
    value: https://doi.org/10.1109/MCS.2024.3503402
    description: published version (not read)
---

A. Hayat, A. Alanqary, R. Bhadani, C. Denaro, R.J. Weightman, S. Xiang, J.W. Lee, M. Bunting,
A. Gollakota, M.W. Nice, D. Gloudemans, G. Zachár, J.F. Davis, M.L. Delle Monache, B. Seibold,
A.M. Bayen, J. Sprinkle, D.B. Work and B. Piccoli, "Traffic Smoothing Using Explicit Local
Controllers: Experimental Evidence for Dissipating Stop-and-go Waves with a Single Automated
Vehicle in Dense Traffic." *IEEE Control Systems* 45(1), 95–110, February 2025. Authors, title,
volume, issue and pages are from Crossref. The values below come from arXiv v1, whose title
page reads "Traffic smoothing using explicit local controllers". The published version was not
compared against it.

**What was read:** the whole preprint (pages are those of arXiv v1).
- **Setting** (p. 2). "Since the expected penetration rate was around 1-3%, each AV was
  surrounded by 30-100 human-driven vehicles." The problem was "designing controls for a single
  AV in a multilane setting (with no lane-changing maneuvers)". The highway "exhibits
  stop-and-go traffic daily during rush hour, and includes more than 150,000 vehicles daily."
- **Earlier limits** (p. 2). Of the ring-road experiments: "limitations remained: the confined
  setting, the single-lane situation, and the artificial environment."
- **Run** (§4, p. 11). "The controller was deployed on a Toyota RAV4 in dense traffic on a
  segment of the four-lane westbound I-24 highway to Nashville, TN … on Wednesday, November
  16th, during the morning rush hour. The results presented in this paper are collected between
  08:10 am and 08:50 am." The car covered 9.33 km and "was located in lane 3". "a close cut-in in
  front of the ego vehicle or following a very strong deceleration by the lead vehicle" could
  disengage the controller.
- **Comparison design** (§5.1, p. 13). Vehicles in front of the AV are compared with vehicles
  behind it in the same lane, and with lane 1, which had no AV: "We use lane 1 for comparison
  (instead of the adjacent lane 2) to reduce the possible spillover effect of the AV on adjacent
  lanes." In the green-box region "the oscillations are completely absorbed by the AV and do not
  propagate to the vehicles behind it." In lane 1 "the wave propagates throughout the entire
  region."
- **Speed variance** (§5.2, p. 13). "The speed variance of the trajectories in front of the AV is
  19.6 m2 · s−2 while the speed variance for the trajectories behind the AV is 9.4 m2 · s−2 . The
  introduction of the AV has a smoothing effect that reduces the speed variance by 52%."
- **Decay with distance** (§5.3 and Table 1, p. 14). "speed oscillations start to reappear after
  around 600 m behind the AV." Table 1, 1400 m in front: −58% to 200 m behind, −52% to 400 and
  600 m, −41% to 800 m, −22% to 1000 m, −11% to 1200 m, +5% to 1400 m. In the bottleneck part of
  the wave, variance fell from 1.73 to 1.08 m²/s².
- **Conclusion** (§6, p. 14). "The controlled AV reduces the overall speed variance of the
  traffic up to 600m behind by around 50%."

Not read: the published version; the appendix on wave-border identification was skimmed only.
The paper analyses one wave on one morning; no statistical test or repeated runs are reported.
