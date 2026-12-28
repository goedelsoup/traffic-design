---
name: Kretz, Hengst & Vortisch 2008 — Vissim's social force model at bottlenecks
description: "Bottleneck flows from an adapted social force model in Vissim against laboratory experiments at 0.4–1.0 m; flow grows linearly with width and one parameter set falls within the experiments' range; read in full from arXiv."
type: paper
obtained: true
retrieved: 2026-12-28
location:
  - kind: url
    value: https://arxiv.org/abs/0805.1788
    description: arXiv preprint, 12 pages, as read
---

T. Kretz, S. Hengst and P. Vortisch, "Pedestrian Flow at Bottlenecks — Validation and
Calibration of Vissim's Social Force Model of Pedestrian Traffic and its Empirical
Foundations." arXiv:0805.1788 (2008).

**What was read:** the whole text. The results are in Figures 7 and 8, not in numbers.

- **The model is adapted.** "Therefore the original Social Force Model ... was adapted ... to fit
  the needs of real life simulations." Its set P0 has a walker radius of 15 cm, two social terms
  (0.5 m/s² over 2.8 m, and 25 m/s² over 0.2 m), τ 0.4 s, λ 0.1, and the five nearest people only.
  None of this is the 1995 set.
- **The test.** 100 walkers through gaps of 40, 50, 60, 70, 80 and 100 cm, ten runs for each of
  eight parameter sets.
- **The result.** With P0 "the simulation gives results within the experimental result area".
  Changing one parameter mostly scaled the flow by a constant factor. One set, with the short
  range cut to 0.05 m, gave "far too large flows".

## Defects

- The authors work for the software's maker, PTV.
- The match is a claim about a figure; no simulated flow is stated.
