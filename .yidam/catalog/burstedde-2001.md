---
name: Burstedde et al. 2001
description: Introduces the floor-field cellular automaton for pedestrian dynamics — 40 × 40 cm cells, one move per 0.3 s step, transition probabilities weighted by a static and a dynamic floor field — and shows lane formation in counterflow; read in full from arXiv.
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/cond-mat/0102397v1
    description: arXiv preprint, version 1 dated 22 February 2001, 22 pages (read in full)
  - kind: url
    value: https://api.crossref.org/works/10.1016/S0378-4371(01)00141-8
    description: Crossref record giving volume 295, issue 3–4, pages 507–525, June 2001 (read)
---

C. Burstedde, K. Klauck, A. Schadschneider and J. Zittartz, "Simulation of pedestrian
dynamics using a two-dimensional cellular automaton." *Physica A* 295(3–4): 507–525, 2001.
The volume, issue and pages are from Crossref. arXiv cond-mat/0102397.

**What was read:** the whole v1 preprint.
- **Cells and time** (§2). "The size of a cell corresponds to approximately 40 × 40 cm2. This
  is the typical space occupied by a pedestrian in a dense crowd". A free pedestrian moves "one
  cell per timestep, i.e. 40 cm per timestep. Empirically the average velocity of a pedestrian
  is about 1.3 m/s". One timestep "is approximately 0.3 sec, i.e. of the order of the reaction
  time".
- **The idea** (abstract). "Long-range interactions between the pedestrians are mediated by a
  so called floor field which modifies the transition rates to neighbouring cells." The aim is
  "to show that the introduction of such a floor field is sufficient to model collective
  effects and self-organization encountered in pedestrian dynamics, e.g. lane formation in
  counterflow through a large corridor."
- **Lane formation** (§3.2). "It is obvious that the lane formation in the periodic system
  works far better than in the open system." In a certain density regime "these lanes are
  metastable", and a fluctuation can make the system "run into a jam".
- **Speed of computation** (§3.2). "0.24 mega updates per second" on a SUN Sparc-10.
- **Claim** (§4). "We have shown that our model is a good starting point for realistic
  applications since it is able to reproduce the basic phenomena encountered empirically."

## Defects

- **No quantitative comparison with data.** The paper says "Quantitative results will
  presented elsewhere." [verified] What it reproduces is qualitative: lanes form. [verified]
- **One speed for everyone.** The 0.3 s step is derived from one average walking speed and one
  cell size, so a free walker in the basic model always moves at that speed. [inference]
