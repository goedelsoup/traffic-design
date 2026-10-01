---
name: "Tordeux, Chraibi and Seyfried 2015 — Collision-free speed model for pedestrian dynamics"
description: "Short conference paper defining a first-order pedestrian model whose speed is an optimal-velocity function of the clear spacing ahead, so that agents cannot overlap, and showing by simulation that it forms counterflow lanes and intermittent bottleneck flow; read in full from arXiv."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://export.arxiv.org/pdf/1512.05597
    description: arXiv preprint 1512.05597v1 (physics.soc-ph), 17 December 2015, 8 pages, as read
  - kind: url
    value: https://arxiv.org/abs/1512.05597
    description: arXiv abstract page
---

A. Tordeux, M. Chraibi and A. Seyfried, "Collision-free speed model for pedestrian
dynamics." arXiv:1512.05597v1 [physics.soc-ph], 17 December 2015; the arXiv comment reads
"TGF'15 Conference, 2015". Authors, title, identifier and date are from the arXiv API and
the title page. The proceedings version was not obtained.

**What was read:**
- **Model** (§2.1, Eq 4 and Fig 2): speed ẋᵢ = V(sᵢ)·eᵢ, where sᵢ is the smallest distance to
  a neighbour in a corridor of width ℓ ahead, and V(s) = min{v₀, max{0, (s − ℓ)/T}}. The
  direction eᵢ is the desired direction plus a sum of exponential repulsions
  a·exp((ℓ − s)/D) from neighbours, normalised. Five parameters: ℓ = 0.3 m, v₀ = 1.2 m/s,
  T = 1 s, a = 5, D = 0.1 m.
- **Collision-free property** (§2.2): because V(s) = 0 whenever s ≤ ℓ, no agent ever moves
  toward a neighbour it touches, so overlaps cannot occur for any direction model.
- **Counterflow** (§3.1; Fig 3): in a 9 × 3 m system, lanes by direction form after an
  organisation time, "for some density levels up to ρ = 6 ped/m²"; with Brownian noise of
  0.1 m/s the lanes break "as soon as ρ ≥ 2 ped/m²".
- **Bottleneck** (§3.2; Fig 4): opposing flows through a 0.6 m opening alternate in
  direction; counterflow volumes are lower than one-way ones.
- **Conclusion** (§4): lanes, intermittent flow and "linear increase of flow with the
  bottleneck width" are reproduced with one parameter set, but "stop-and-go phenomena can not
  be described".

**Defects noticed:**
- No empirical data are compared. "Reproduction of empirical phenomena" means the right
  qualitative patterns appear, not that any measured flow or speed is matched.
- The linear increase of flow with bottleneck width is claimed in the conclusion but not
  shown in the paper.
- T = 1 s is used here, while the escalator study built on this model fits T = 0.15–0.30 s;
  the paper gives no basis for its value.
- Fig 2 shows two repulsion distances, D = 0.1 m and D = 0.02 m, but the text names only
  one D and does not say what the second applies to. The escalator study built on this model
  uses 0.02 m for walls, which suggests that reading. [inference]
