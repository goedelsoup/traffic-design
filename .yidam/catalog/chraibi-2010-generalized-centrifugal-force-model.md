---
name: "Chraibi, Seyfried & Schadschneider 2010 — Generalized centrifugal-force model for pedestrian dynamics"
description: "A force-based pedestrian model with velocity-dependent elliptical bodies, which drops the collision-detection step of the earlier centrifugal force model; the trade-off between overlap and oscillation as the repulsion strength grows, and the fundamental diagram simulated in single file and in a 1 m corridor against experimental data; read in full from arXiv."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/1008.4297v2
    description: arXiv preprint v2, 24 September 2010 (full PDF read)
  - kind: url
    value: https://doi.org/10.1103/PhysRevE.82.046111
    description: published version, Physical Review E 82(4), 046111 (2010)
---

M. Chraibi, A. Seyfried and A. Schadschneider, "Generalized centrifugal-force model for
pedestrian dynamics." *Physical Review E* 82(4), 046111 (2010). Bibliographic details from
Crossref. The arXiv v2 copy was read; the published version was not.

## What was read

The whole arXiv text, including the appendices.

- **Aim.** "A spatially continuous force-based model for simulating pedestrian dynamics is
  introduced which includes an elliptical volume exclusion of pedestrians." (Abstract.) The
  authors restrict themselves to corridors and seek to describe them "with a unique set of
  parameters". (§I.)
- **Equation of motion.** Each pedestrian's mass times acceleration is a driving force plus
  repulsive forces from other pedestrians and from walls (Eq. 3). The driving force relaxes
  the velocity towards a desired velocity with time constant τ (Eq. 4). (§I–II.)
- **Repulsion.** Repulsion acts only on those within the angle of vision, "180◦", and is
  strongest for someone straight ahead (Eq. 8). It depends on relative velocity, so that
  "slower pedestrians are not affected by the presence of faster pedestrians in front of
  them". (§II.) The generalized model adds the pedestrian's own desired speed to the
  numerator, scaled by "a free parameter η to adjust the strength of the force" (Eq. 10), and
  divides by the clear distance between body edges (Eqs. 19–20). (§III–IV.)
- **Overlap against oscillation.** "On one hand, increasing the strength of the repulsive
  force with the aim of excluding overlapping during simulations leads to oscillations in the
  trajectories of pedestrians." Reducing it "leads inevitably to overlapping between
  pedestrians". (§III.) In 200 simulated evacuations of 35 people from a 4 m × 4 m room with a
  1.2 m exit, overlap fell and oscillation rose as η grew (Fig. 4). "Unfortunately, it is not
  possible to adjust the strength of the repulsive force by means of η in order to get an
  overlapping-free and meanwhile an oscillation-free simulation." The optimal η is "given by
  the intersection of the curves". (§III.)
- **Body shape.** Each pedestrian is an ellipse. The semi-axis along the direction of motion
  grows with speed, a = amin + τa vi (Eq. 21). The lateral semi-axis, standing for "the
  lateral swaying of pedestrians", shrinks from bmax at rest to bmin at the free speed
  (Eq. 22). The authors note that "ellipses are closer to the projection of required space of
  the human body on the plane". (§V.)
- **Walls.** Each wall acts through "three static point masses" (Fig. 6). "The number of
  point masses have been chosen by a process of trial and error." (§VI B.)
- **Numerics and parameters.** Cut-off radius "rc = 2 m"; Euler integration with "∆t = 0.01
  s". "The desired speeds of pedestrians are Gaussian distributed with mean µ = 1.34 m/s and
  standard deviation σ = 0.26 m/s." τ is 0.5 s and mass is set to unity. "We set amin = 0.18
  m and τa = 0.53 s". Calibration gave "bmin = 0.2 m and bmax = 0.25 m". (§VI C, §VII.)
- **Fundamental diagram.** Single file was simulated in a 26 m periodic corridor and compared
  with experimental data (Fig. 8). Two-dimensional flow was simulated in "a 25 m × 1 m
  corridor with periodic boundary conditions" and compared with data from the HERMES project
  (Fig. 9). "With the chosen dimensions of the semi-axes a and b the model yields the right
  relation between velocity and density both in single-file movement and wide corridors,
  although only a corridor width of 1 m was investigated." Ellipses give a fundamental
  diagram that is "an upper bound for that of circular ones, especially at low and medium
  densities". (§VII.)
- **Limits stated.** "the model contains free parameters that have to be tuned adequately to
  adapt the model to a given scenario." "Phenomena like cooperation, changing lanes and
  overtaking are not reproduced, especially in bi-directional flow." (§VIII.)

## Defects noticed

- **Agreement judged by eye.** Figs. 8 and 9 set simulated against measured points; no fit
  statistic is given.
- **"wide corridors" from one width.** The two-dimensional claim rests on a single 1 m
  corridor, as the authors say.
- **η for the corridors not found.** The text read does not state which η was used for the
  fundamental-diagram runs.
- **Calibration and test share data.** amin, τa, bmin and bmax were set to fit the same kind of
  data the diagrams are then compared with; no held-out geometry is tested.
- **Unidirectional only.** No counterflow, bottleneck flow or evacuation time is compared with
  measurements.
- **Equations garbled in text extraction.** The formulas were read from the PDF layout; their
  symbols are paraphrased here, not quoted.
