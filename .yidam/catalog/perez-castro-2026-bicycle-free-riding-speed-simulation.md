---
name: "Pérez Castro et al. 2026 — Microscopic simulation of free riding speed dynamics in bicycle traffic: modeling heterogeneous context-dependent effects"
description: "Three free-riding speed models for cyclists, built in SUMO and fitted to 1 Hz trajectories from 57 commuters on instrumented bicycles in Linköping and Wuppertal, model speed as a function of gradient, accumulated climb, curvature, intersections and wind. A power-based model tracked observed speeds most closely, and SUMO's default constant-speed model had about two to three times the speed error. The fit was not checked on held-out data. Read in full from the Europe PMC full text."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC13309020
    description: Europe PMC full text (PMC13309020), as read via the fullTextXML REST endpoint; CC BY 4.0
  - kind: url
    value: https://doi.org/10.1371/journal.pone.0351469
    description: publisher DOI
---

G. Pérez Castro, D. Belikhov, F. Johansson, H. Kaths and J. Olstam, "Microscopic simulation of
free riding speed dynamics in bicycle traffic: Modeling heterogeneous context-dependent
effects." *PLOS One* 21(6) (2026) e0351469, published 26 June 2026. Authors, title, journal,
volume, issue, article number and date are from Crossref.

**What was read:** the whole article, including Tables 1 and 2 and Algorithms 1–6. Figs 1–6,
which hold the speed distributions and every RMSE value, were not read as images, and S1
Appendix and S1–S3 Figs were not obtained.

- **Data.** "A total of 57 (28 in Linköping and 29 in Wuppertal) bicycle commuters completed
  a single circuit route on their own traditional (non-electric) bicycle", logging GPS,
  speed, power and wind speed at 1 Hz. The Linköping route was 5 km of separated paths with
  grades up to 6%; the Wuppertal route was about 3 km on a road shared with motor traffic,
  with grades up to 10%. About 75% were men. Segments the rider flagged as constrained by
  others or by signals were dropped: 3.6% and 8.9% of the data. (§3.1.)
- **Desired speed** is defined as the steady speed on straight, flat (±1%) segments in low
  wind (<3 m/s), with acceleration within ±0.03 m/s². (§3.2.1.)
- **Physics.** Eq. 1–2: v̇ = (1/M)[η p/v − F], with F = ½·CdA·ρ·(v+w)² + Crr·m·g + α0 + α1·v +
  m·g·s(x), where w is the wind in the direction of travel and s the gradient. (§3.2.2.)
  Table 2 means for Linköping: m 101.5 kg, CdA 0.695 m², Crr 0.007, from coast-down tests.
  Wuppertal used literature values (CdA 0.559, Crr 0.008), because wind was not measured
  there.
- **Mixed-effects speed model, Table 1** (fixed effects, Linköping / Wuppertal):
  - intercept 6.105 / 6.081 m/s;
  - uphill gradient −0.072 / −0.190 m/s per 1%;
  - downhill gradient +0.049 / +0.462 m/s per 1%;
  - elevation gain −0.179 / −0.039 (m/s per m);
  - curvature −5.661 (Linköping only);
  - intersection −0.480 / −0.054 m/s;
  - wind −0.275 per m/s of headwind (Linköping only).
  Random-effect SD of the intercept: 0.861 / 1.289 m/s. Marginal R² 0.339 / 0.714; conditional
  0.757 / 0.918. "p-values<0.05 for all model estimates."
- **Power model, Table 1.** The intercept is 174 W in Linköping and 132 W in Wuppertal. Power
  rises 28.6 and 25.1 W per 1% of uphill gradient. "As infrastructure becomes more physically
  limiting, heterogeneity in individual speeds and powers diminishes." (§4.)
- **Results.** "the physics model most closely aligns with the observed mean speed and
  acceleration along the route". Without context dependency, "speed RMSE for the whole route
  is approximately twice as high in Linköping and three times higher in Wuppertal". KraussPS
  "may systematically overestimate speeds on uphills and underestimate speeds on downhills."
  (§5.) Simulation limits are amax = 1.2 m/s² and bmax = 3 m/s². (§4.)
- **Stated limits.** "all available data are used for model calibration, leaving no
  independent dataset for validation"; only frequent commuters on non-electric bicycles took
  part; each rider was simulated alone, so no interactions were tested. (§6.)

**Defects noticed:**

- The evaluation is in-sample. The comparison with SUMO's models shows fit, not predictive
  accuracy on a new route or population.
- The RMSE results are given only in figures and as the ratios "twice" and "three times"; no
  RMSE value in m/s appears in the text.
- The authors say curves and intersections "often occur together". So the curvature and
  intersection coefficients may share each other's effect, and the large gap between sites in
  the intersection effect (−0.48 against −0.05 m/s) may come from that.
- The downhill coefficient differs almost tenfold between sites (0.049 against 0.462 m/s per
  1%), and the two routes also differ in road type, so the site contrast is not only a
  topography contrast. [inference]
- Wind and curvature terms exist for one site only, so the wind effect rests on 28 riders.
- The Krauss baseline shows "occasional peaks of sudden deceleration and acceleration,
  possibly due to unresolved issues within the simulator", which may inflate its error.
