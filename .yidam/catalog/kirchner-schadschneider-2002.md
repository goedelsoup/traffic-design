---
name: Kirchner and Schadschneider 2002
description: Evacuation of a large room in the floor-field cellular automaton; evacuation time depends non-monotonically on the coupling to the dynamic field, with ordered, optimal and disordered regimes, and two doors work best set well apart; read in full from arXiv.
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/cond-mat/0203461v1
    description: arXiv preprint, version 1 dated 22 March 2002, 19 pages (read in full)
  - kind: url
    value: https://api.crossref.org/works/10.1016/S0378-4371(02)00857-9
    description: Crossref record giving volume 312, issue 1–2, pages 260–276, September 2002 (read)
---

A. Kirchner and A. Schadschneider, "Simulation of evacuation processes using a
bionics-inspired cellular automaton model for pedestrian dynamics." *Physica A* 312(1–2):
260–276, 2002. The volume, issue and pages are from Crossref. arXiv cond-mat/0203461.

**What was read:** the whole v1 preprint.
- **Purpose** (§1). "Our motivation here is rather the determination and classification of
  the different types of behaviour exhibited by the model than a realistic application."
- **Update rule** (§2.3, eq. 1). pij = N exp(kD Dij) exp(kS Sij)(1 − nij)ξij, with nij the
  occupation number, ξij = 0 for walls and N a normalisation. Conflicts between pedestrians
  aiming at the same cell "are resolved by a probabilistic method". Update is parallel.
- **The two fields** (§2.1–2.2). The static field S "describes the shortest distance to a an
  exit door". The dynamic field D is a virtual trace: when a particle leaves a cell, "D of the
  starting place is increased by one", and each unit of it decays with probability δ and
  diffuses with probability α per step.
- **The couplings** (§3.1). "A large kS implies a motion to the exit on the shortest possible
  path." "So the case kS ≪ 1 is relevant for processes in dark or smoke-filled rooms". "A
  large value of kD implies a strong herding behaviour".
- **Set-up** (§3.1). "We consider a grid of size 63 × 63 sites with an exit of one cell in the
  middle of one wall." At ρ = 0.3 there are 1116 particles. Times are "averaged over 500
  samples" and measured in steps of "about 0.3 sec/timestep".
- **Result** (§3.1). "The most interesting point is non-monotonic behaviour of T (kD) with the
  occurrence of minimal evacuation times for non-vanishing small values of the sensitivity
  parameter kD". It "is most pronounced for intermediate coupling (kS ≈ 0.4)" and "very weak
  for strong coupling to S (e.g. kS ≈ 10)".
- **Three regimes** (§3.1). An "ordered regime" with strong kS and very small kD; a
  "disordered regime" with strong kD and weak kS, which "leads to a maximal value of the
  evacuation time" and is "typical for panic situations"; and "an optimal regime" between.
- **Density** (§3.1). "In the density regime ρ ≈ 0.005 a queue in front of the door begins to
  form". The evacuation time "then increases nearly linearly with growing density due to
  clogging."
- **Two doors** (§3.3). A 102 × 102 grid; a door two cells wide is split into two one-cell
  doors with gaps from 2 to 98. "In the ordered regime, the evacuation time is almost
  uninfluenced by the gap size." In the other two, "one finds minimized evacuation times for a
  wide area of the gap length ranging from about 20 to 80 cells", and "A gap size of 40 cells
  between the doors leads to maximised flow values in the optimal and disordered regime."
- **Calibration** (§4). "For realistic applications a procedure to determine the coupling
  parameters is needed."

## Defects

- **No data.** No evacuation time is compared with an observed one. [verified]
- **The conclusions contradict the model.** §4 says the most realistic results come from "the
  velocity density dependent field with repulsive interactions as used in the original
  definition of the model". [verified] The model as defined, and the same section's last
  paragraph, use "an attractive coupling" to that field. [verified]
- **A one-cell door.** At the 40 cm cell of [Burstedde et al. 2001](burstedde-2001.md), the
  63 × 63 room's exit is 0.4 m wide and passes one person at a time. [inference] The room is
  about 25 m square. [inference]
- **Couplings fixed in time.** The authors assume "the coupling constants do not change during
  the process". [verified]
