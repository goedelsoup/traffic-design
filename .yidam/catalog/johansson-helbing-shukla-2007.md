---
name: Johansson, Helbing & Shukla 2007 — Social force model specified by evolutionary adjustment to video tracking data
description: "Social force parameters fitted to pedestrian trajectories from three videos and to Weidmann's fundamental diagram: fitness of four interaction specifications, poorly identified A and B, a 180° sensitivity angle, and a caution on transferring calibrations; read in full from the arXiv preprint."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/0810.4587
    description: arXiv preprint 0810.4587v1, 25 October 2008, 19 pages, as read
  - kind: url
    value: https://doi.org/10.1142/s0219525907001355
    description: published version, Advances in Complex Systems 10 (supp02), 271–288 (2007), from Crossref (not read)
---

A. Johansson, D. Helbing and P. K. Shukla, "Specification of the social force pedestrian
model by evolutionary adjustment to video tracking data." *Advances in Complex Systems* 10
(supp02): 271–288, December 2007. Authors are from the preprint's title page. The preprint is
titled "Specification of a Microscopic Pedestrian Model by Evolutionary Adjustment to Video
Tracking Data"; the published title, journal, volume, pages and date are from Crossref. The
text read is the arXiv preprint, posted in October 2008; whether it differs from the published
version is not known. Page numbers below are the preprint's.

**What was read:** the whole preprint.
- **Model** (pp.2–3): the acceleration form of the social force model with a fluctuation term,
  an angular weight w = λ + (1 − λ)(1 + cos φ)/2 (eq. 5), and a circular interaction force
  scaled by A and decaying over B (eq. 6). "In very crowded situations, additional physical
  contact forces come into play" — the fitted model leaves them out. Weidmann's fundamental
  diagram is eq. (1), with free speed 1.34 m/s and jam density 5.4 m⁻².
- **Data** (p.4, Figure 1 caption): videos of an escalator entrance and exit, of "Free movement
  in a shopping mall in Budapest", and of a "Pedestrian crossing experiment with students". "At
  least in the first two cases, pedestrians did not know they were recorded. Therefore, it can
  be assumed that their behavior was not influenced and representative for middle European
  conditions."
- **Fitness** (pp.5–6): one pedestrian is simulated "for T = 1.5 seconds" among the tracked
  others, and the relative error of its position is averaged "over the 30% central values".
  The best parameter set reached "−0.39. This value reflects in some sense the stochasticity
  and/or heterogeneity of individual behaviors." Without social forces (A = 0) the fitness was
  "−0.66".
- **Table 1** (p.10): fitness −0.60 for the circular specification, −0.59 for elliptical I and
  −0.39 for elliptical II, with λ fitted; with λ fixed at 1 (isotropic), −0.65, −0.67 and
  −0.47. The best set is elliptical II with "A = 0.04, B = 3.22, λ = 0.06".
- **Elliptical I is the 1995 specification** (pp.6–9, re-read 2026-12-28): eq. (9) is eq. 4 of the
  1995 paper, "in order to take into account the length v_β Δt of the stride (step size) of
  pedestrian β". Its force is written out in eq. (11). The authors set it aside: "we will not
  consider the elliptical specification I anymore". No value of Δt is given for either ellipse.
- **Identifiability** (p.10): "for each video, there was actually a broad range of parameter
  combinations of A and B which performed almost equally well, while the optimal value of the
  anisotropy parameter was λ = 0.11 ± 0.07." The best set, run with periodic boundaries, gives a
  fundamental diagram compared with Weidmann's in Fig. 8; "with additional fine tuning, it will
  be possible to make an even better fit".
- **Heterogeneity** (p.10): extra speed-dependent parameters help little; "the deviation of the
  fitness value from 0 is mainly caused by the heterogeneity of pedestrian behaviors."
- **Angle** (p.11): "pedestrians are only sensitive to what happens inside an 180 degree angle
  in front of him or her".
- **Distance** (p.13): the interaction strength measured from trajectories fits an exponential
  with "A = 0.53, B = 1.0. From the simulation with the circular model the resulting parameters
  A = 0.42, B = 1.62 are quite close."
- **Summary** (pp.16–17): "the simplest specification of the interaction forces in the social
  force model almost performed as well as velocity-dependent specifications with more
  parameters." "pedestrian simulations are now a useful tool for the planning of pedestrian
  facilities and mass events, if properly calibrated." "measurement and calibration results
  should be transfered from one place to another only with care, as the maximum flow and density
  values are largely influenced by the body size distribution."

Not read: the published version. Section 4's large-scale applications (a ship staircase, the Jamarat
Bridge, a Dresden city simulation) were read but are illustrations, not tests against data.
