---
name: Helbing & Molnár 1995
description: The social force model of pedestrian dynamics — model definition, simulation parameters, and simulated lane formation and door oscillations; read in full from arXiv.
type: paper
obtained: true
retrieved: 2026-10-25
location:
  - kind: url
    value: https://arxiv.org/abs/cond-mat/9805244
    description: arXiv preprint (abstract and full PDF read)
  - kind: url
    value: https://doi.org/10.1103/PhysRevE.51.4282
    description: published version, Physical Review E 51, 4282–4286 (1995)
---

D. Helbing and P. Molnár, "Social force model for pedestrian dynamics." *Physical Review E*
51, 4282–4286 (1995). The arXiv copy was posted on 20 May 1998.

**What was read:** the whole arXiv text, on 2026-09-30, and again on 2026-10-25 for
city-engine's questions on the 1995 set (PDF sha256 9eee6fd4…6746a9).
- **Model.** The pedestrian's preferred velocity w changes as dw/dt = F(t) + fluctuations
  (eq. 10). F sums four terms:
  - a relaxation toward the desired velocity v⁰e over a time τ;
  - repulsion from other pedestrians, through an elliptical potential that accounts for their
    step;
  - repulsion from borders;
  - time-decaying attraction to people or objects.

  Interactions behind the pedestrian are weighted by c < 1 (eq. 7). The realized velocity is
  w capped at v_max (eqs. 11–12).
  - **The ellipse (eq. 4).** 2b = √((‖r_αβ‖ + ‖r_αβ − v_β Δt e_β‖)² − (v_β Δt)²), where b is
    the semi-minor axis. s_β := v_β Δt "is of the order of the step width of pedestrian β".
  - **The angle of sight (eq. 7).** The weight is 1 if e · f ≥ ‖f‖ cos φ, and c otherwise,
    so φ is the half-angle. Eq. 8 applies it to the pedestrian term, as w(e_α, −f_αβ), and to
    the attraction term. It gives none for borders, though eq. 9 writes F_αB with e_α among
    its arguments.
  - **Borders (eq. 5).** A repulsive, monotonic decreasing potential of the distance to the
    nearest piece of border. Nothing else in the text stops a pedestrian crossing one.
  - **Fluctuations (eq. 10).** Their causes are described: ambiguous situations, and
    deviations from the usual rules. No amplitude or distribution is given. The authors call the result "nonlinearly coupled Langevin
  equations". There is no mass term.
- **Simulation parameters.**
  - Desired speed: Gaussian, mean 1.34 m/s, standard deviation 0.26 m/s, with v_max = 1.3 v⁰.
  - τ = 0.5 s. Smaller τ makes the pedestrians walk "more aggressive".
  - Repulsion: V⁰ = 2.1 m²/s², σ = 0.3 m; U⁰ = 10 m²/s², R = 0.2 m.
  - Δt = 2 s; angle of sight 200°; c = 0.5.
  - No attraction or fluctuations were used in the simulations.
  - On the exponential potentials (eq. 13): "Potentials with a hard core would be more
    realistic, of course, but they will not yield other results since the simulated
    pedestrians always keep enough distance." No bound on the force is given.
  - Walkways are 10 m wide. Pedestrians enter at the ends at random positions. Fig. 3 is at
    0.3 pedestrians/m².

  The parameters are described only as "compatible with empirical data".
- **Results.**
  - Lanes of same-direction walkers form above a critical density, on a 10 m walkway.
  - The number of lanes scales linearly with walkway width (Fig. 3, at 0.3 persons/m²).
  - With two groups passing a narrow door in opposite directions, the passing direction
    oscillates.

  Unidirectional clogging at an exit is not among the results.
