---
name: "Moussaïd, Helbing & Theraulaz 2011 — How simple rules determine pedestrian behavior and crowd disasters"
description: "A pedestrian model in which each walker chooses a direction and speed from the distance to the first collision along each candidate line of sight, with contact forces only at extreme density; checked against laboratory avoidance trajectories, an empirical velocity-density relation and crowd-turbulence statistics; read in full from arXiv."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/1105.2152v1
    description: arXiv preprint v1 (full PDF read, main text and figure captions; the SI was not read)
  - kind: url
    value: https://doi.org/10.1073/pnas.1016507108
    description: published version, PNAS 108(17), 6884–6888 (2011)
---

M. Moussaïd, D. Helbing and G. Theraulaz, "How simple rules determine pedestrian behavior
and crowd disasters." *Proceedings of the National Academy of Sciences* 108(17), 6884–6888
(2011). Bibliographic details from Crossref. The arXiv v1 copy was read; the published
version and the Supporting Information were not.

## What was read

The main text, Material and Methods, and the four figure captions. A later reading rendered
pp. 14–15 of the arXiv PDF and read Figs. 2A and 3A as images. Printed page = PDF page.

- **The objection to force models.** Social force models "are based on the superposition of
  binary interactions". This "raises many theoretical issues, such as how to integrate the
  binary interactions", "how to determine influential neighbors" and "how to weight their
  influence". (Introduction.)
- **What a walker sees.** "For all possible directions α in [- φ , φ ]", the model computes
  "the distance to the first collision f (α ) , if pedestrian i moved in direction α at speed
  v i0 , taking into account the other pedestrians’ walking speeds and body sizes." With no
  collision, f(α) "is set to a default maximum value dmax", which the authors call the
  walker's horizon distance. (Model.)
- **First heuristic, direction.** "A pedestrian chooses the direction α des that allows the
  most direct path to destination point Oi, taking into account the presence of obstacles".
  It minimises d(α)² = dmax² + f(α)² − 2·dmax·f(α)·cos(α0 − α), where α0 "is the direction of
  the destination point". (Model.)
- **Second heuristic, speed.** "A pedestrian maintains a distance from the first obstacle in
  the chosen walking direction that ensures a time to collision of at least τ ." The desired
  speed is v_des = min(v0, dh/τ), with dh the distance to the first obstacle in the chosen
  direction. Walkers adapt "with a relaxation time τ of 0.5 seconds". (Model.)
- **Bodies.** A body is a circle "of radius ri = mi /160", with mass "e.g. uniformly
  distributed in the interval [60kg 100kg]". (Model.)
- **Contact forces only when crowded.** "In contrast to social force models, however, the
  interaction terms f ij and f iW are non-zero only in extremely crowded situations, but not
  under normal walking conditions." (Model.)
- **Two-person trajectories.** In a 2006 Bordeaux corridor "of 7.88m length and 1.75m width",
  "A total of 40 participants" passed a standing person or a person walking the other way;
  "A total of 148 and 123 trajectories were reconstructed for conditions 1 and 2
  respectively." "The model predicts individual avoidance trajectories that agree very well
  with the experimentally observed trajectories under both conditions". (Methods; Results;
  Fig. 2.)
- **Lanes.** "For bidirectional traffic in a street, assuming random initial positions of
  pedestrians, we find that flow directions separate spontaneously after a short time".
  (Results.)
- **Speed and density.** "The velocity-density relation predicted by the model agrees well
  with empirical data (21)". Reference 21 is Older (1968), "Movement of pedestrians on
  footways in shopping streets". (Results; references.) The simulation is "a street of
  length l=8m and width w=3m" with "6 to 96" pedestrians and "periodic boundary conditions".
  "The occupancy corresponds to the fraction of area covered by pedestrian bodies." (Fig. 3.)
- **Stop-and-go waves.** The model estimates "the backward propagation speed of the wave
  (approximately 0.6 m/s)" and "the density interval where stop-and-go waves occur (at
  occupancy levels between 0.4 and 0.65, i.e. 40 to 65% spatial coverage)". (Results.)
- **Turbulence.** At an occupancy of 0.98 before a bottleneck, "The distribution of
  displacements predicted by the model is well approximated by a power law with exponent
  1.95 ± 0.09". The empirical slope cited is "k = −2.01± 0.15". (Results; Fig. 4.)
- **Parameters.** Fig. 2: "τ =0.5s, φ =75°, dmax=10m", "v i0 =1.3 m/s". Fig. 3: "τ =0.5s,
  φ =45°, dmax=8m", with desired speed drawn from "a normal distribution with mean value 1.3
  m/s and standard deviation 0.2". (Figure captions.)
- **Fig. 3A as plotted** (p. 15, read by eye). The simulation curve has 16 points, at
  occupancy about 0.05, 0.10, … 0.80. The caption's 6 to 96 pedestrians on the 8 × 3 m street
  is 16 values in steps of 6, or 0.25 to 4.0 persons per m². The circled regime markers 1–4
  sit at about 0.25, 0.4, 0.6 and 0.75. Fig. 2A (p. 14) draws the standing pedestrian as a
  disk, but its axes are not to equal scale (about 0.57 m tall, 0.75 m wide when read off
  each axis), so it cannot fix body size.
- **Contact stiffness.** In the PDF's text layer the "3" after "k=5.10" is raised and set
  smaller than the line (p. 15), so the caption reads k = 5·10³.
- **Proposed uses.** "the improvement of architectures and exit routes, as well as the
  organization of mass events". (Discussion.)

## Defects noticed

- **Parameters differ between tests.** The two-person runs use φ = 75° and dmax = 10 m; the
  crowd runs use φ = 45° and dmax = 8 m. No single parameter set is shown to pass every test.
- **Agreement is judged by eye.** No error measure is given for the trajectory or the
  velocity-density fits.
- **Old and distant density data.** The velocity-density check is against Older (1968),
  shopping-street footways, read in this paper only as plotted dots.
- **Stop-and-go figures are simulated.** The 0.6 m/s wave speed and the 0.4–0.65 occupancy
  band are model outputs; the paper sets no measured wave speed beside them.
- **Contact stiffness flattened in extraction.** Plain text extraction gives "k=5.103"; the
  PDF sets the 3 as a superscript, so k = 5·10³.
- **Body size has no unit, and the printed formula does not fit the figures.** Read in
  metres, r = m/160 gives radii of 0.375–0.625 m for 60–100 kg, a body 0.75–1.25 m across.
  Fig. 3A's occupancies imply about 0.2 m² per body, a radius near 0.25 m, which is m/320 at
  80 kg. So m/160 reads as the diameter. That is an inference from
  plotted points, not stated.
- **Turbulence run.** The Fig. 4 caption gives "360 pedestrians during 240 seconds in a
  corridor of length l=10m and width w=6m, with a bottleneck of width 4 m, assuming periodic
  boundary conditions". The bottleneck's length is not given, so the crowd's area, and its
  density in persons per square metre, cannot be worked out exactly.
- **SI not read.** Table S1, the lane-formation figure S2 and the Duisburg analysis S4 are in
  the Supporting Information, which was not obtained.
