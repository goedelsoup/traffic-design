---
name: Stern et al. 2018 — dissipation of stop-and-go waves via control of autonomous vehicles
description: "Transp. Res. Part C 89:205–221; ring-road experiments with 21–22 cars in which controlling one vehicle damped the waves; arXiv v1 read in full."
type: paper
obtained: true
retrieved: 2026-09-30
location:
  - kind: url
    value: https://arxiv.org/abs/1705.01693
    description: arXiv preprint v1, 4 May 2017 (read in full)
  - kind: url
    value: https://doi.org/10.1016/j.trc.2018.02.005
    description: published version (not read)
---

R.E. Stern, S. Cui, M.L. Delle Monache, R. Bhadani, M. Bunting, M. Churchill, N. Hamilton,
R. Haulcy, H. Pohlmann, F. Wu, B. Piccoli, B. Seibold, J. Sprinkle and D.B. Work,
"Dissipation of stop-and-go waves via control of autonomous vehicles: Field experiments."
*Transportation Research Part C* 89, 205–221, 2018. Authors and journal reference are from
the arXiv API. The values below come from arXiv v1. The published version was not compared
against it.

**What was read:** the whole preprint.
- **Setup** (§2.1).
  - A single-lane ring of 260 m circumference, "with 21 to 22 vehicles depending on the
    experiment".
  - One car, the University of Arizona CAT Vehicle, could switch to automatic longitudinal
    control. A human steered it at all times.
  - The other drivers were University of Arizona employees with no special training.
- **Instructions** (§2.2). "Drive as if you were in rush hour traffic. Follow the vehicle
  ahead without falling behind. … But put an emphasis on catching up to the vehicle ahead, if
  a gap starts opening up." This was meant to stop the drivers smoothing waves themselves.
- **Waves.** "Traffic waves appear in all experiments". They were allowed to persist for at
  least 45 s before control was switched on.
- **Table 3** (first wave interval → best controlled interval).
  - Experiment A (FollowerStopper, a fixed desired speed): velocity s.d. 3.31 → 0.64 m/s
    (−80.8%); fuel 24.6 → 14.1 l/100 km (−42.5%); braking 8.58 → 0.12 events/veh/km;
    throughput 1827 → 2085 veh/h (+14.1%).
  - Experiment B (a trained human holding a speed): velocity s.d. −49.5%; fuel −22.1%;
    braking −76.2%; throughput +9.8%.
  - Experiment C (PI controller with saturation, 22 cars): velocity s.d. −54.7%; fuel
    −28.1%; braking −74.4%; throughput −2.5%.
- **Table 1** (Experiment A).
  - At a set point of 8.00 m/s, faster than the flow, a wave returned: velocity s.d.
    1.56 m/s.
  - Throughput is computed as (n/L)·v̄.
- **Limits** (§5). "The presented ring experiments represent a stretch of single-lane
  roadway". "To fully quantify the benefits of Lagrangian actuators on urban freeways, future
  multi-lane experiments are needed."
