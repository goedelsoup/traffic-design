---
name: "Seyfried, Steffen & Lippert 2006 — Basics of modelling the pedestrian flow"
description: "A one-dimensional social force model run on a periodic 17.3 m ring against the authors' single-file speed–density data. The model is modified so that the force points only forward and acts only from the person in front, with a speed-dependent required length d = a + bv. With constant size the curvature is wrong; b = 0.56 s fits the data but the measured 1.06 s does not; a remote force with constant size gives density waves the experiments do not show. Read in full from arXiv."
type: paper
obtained: true
retrieved: 2026-11-27
ttl_days: 1825
location:
  - kind: url
    value: https://arxiv.org/abs/physics/0506189v2
    description: "arXiv preprint v2 (full PDF read)"
  - kind: identifier
    value: arXiv:physics/0506189
    description: "arXiv identifier"
  - kind: identifier
    value: doi:10.1016/j.physa.2005.11.052
    description: "Physica A 368(1): 232–238 (2006); the published version was not read"
---

Armin Seyfried, Bernhard Steffen and Thomas Lippert, "Basics of Modelling the Pedestrian
Flow", *Physica A* 368(1) (2006) 232–238. The arXiv v2 copy was read; its licence was not
checked.

## What was read

- **The model.** A one-dimensional social force model: a driving term (v0 − v)/τ with
  τ = 0.61 s, and a repulsion of the form used by Helbing, Farkas and Vicsek 2000.
  Simulated on a periodic system of 17.3 m, with desired speeds drawn from a normal
  distribution of mean 1.24 m/s and spread 0.05.
- **Why it is modified.** A symmetric force between neighbours can give backward speeds, or
  speeds above v0. So the force is made to point only in the direction of intended motion,
  only the person in front acts, and the space a person needs grows with speed, d = a + bv.
- **Hard bodies, no remote force** (Fig. 1). With b = 0, constant size, the curvature of the
  speed–density relation is the wrong sign. With b = 0.56 s the agreement is good. With
  b = 1.06 s, the value the same group measured, it is not.
- **With a remote force** (e = 0.07 N, f = 2; Fig. 2). With b = 0.56 the remote force changes
  little. With b = 0 the relation is qualitatively different: a velocity gap near
  1.2 persons per metre, from density waves. The experiments show no sign of such waves.
- **Conclusion.** The authors say a model that reproduces the right macroscopic relation
  "does not necessarily describe correctly the microscopic situation". They put this down to
  the model's short-sightedness, and ask for consistency at the microscopic level before the
  model is used on real scenarios.

## Defects

- **Not the 1995 model.** The forward-only, nearest-neighbour force with a speed-dependent
  length is a variant, and the paper does not run the original pairwise, all-neighbour form
  in single file.
- **One data set.** The comparison is with the authors' own ring-corridor experiment, of
  which they are also the measurers.
- **Short paper.** Fits are judged by eye from figures; no error measure is given.
