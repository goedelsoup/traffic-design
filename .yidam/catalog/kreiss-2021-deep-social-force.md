---
name: Kreiss 2021 — Deep Social Force, and its implementation of the 1995 model
description: "Open re-implementation of the 1995 social force model's walkway and narrow-door examples; its code fixes the ellipse step at 0.4 s, not the 2 s the 1995 paper prints; paper's relevant sections and the code file read."
type: paper
obtained: true
retrieved: 2026-12-28
location:
  - kind: url
    value: https://arxiv.org/abs/2109.12081
    description: arXiv preprint, §3 read
  - kind: url
    value: https://github.com/svenkreiss/socialforce/blob/8d1fba69667f949175dc8575857fb4780afedb9a/socialforce/potentials/pedped_1d.py
    description: "code, class PedPedPotential, at the commit read"
---

S. Kreiss, "Deep Social Force." arXiv:2109.12081 (2021), with the socialforce package.

**What was read:** §3 of the paper, and `pedped_1d.py`, `field_of_view.py` and `simulator.py` in
the package at commit 8d1fba6.

- **The 1995 examples (§3).** The walkway and the narrow door are "re-implemented here with
  modern software tools". The paper's study of lane formation "is not reproduced here". Groups
  passing the door in turn are reproduced, but "only ... when the pedestrians have a preferred
  walking speed distribution".
- **The step.** The code's walker potential takes V⁰ = 2.1 and σ = 0.3 from 1995 and sets
  `delta_t_step = 0.4` for the ellipse. Its ellipse points along the desired direction. Neither
  the paper's §3 nor the code file says why the step is not 2 s.

## Defects

- The choice of 0.4 s is unexplained, so it shows what one implementer used, not that 2 s is an
  error.
