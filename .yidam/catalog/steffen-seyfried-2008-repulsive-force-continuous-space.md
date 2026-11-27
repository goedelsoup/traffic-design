---
name: "Steffen & Seyfried 2008 — The repulsive force in continuous space models of pedestrian movement"
description: "Works backwards from the single-file speed–spacing relation to what a repulsive force would have to be. Any force that depends on distance alone is either too strong for walking in file or too weak to stop a head-on collision; if pair forces add, as in the original social force model, the implied force points the wrong way below 0.45 m. The authors propose about one second of foresight and only the closest interaction. Read in full from arXiv."
type: paper
obtained: true
retrieved: 2026-11-27
ttl_days: 1825
location:
  - kind: url
    value: https://arxiv.org/abs/0803.1319v1
    description: "arXiv preprint v1, March 2008 (full PDF read); no journal reference is given"
  - kind: identifier
    value: arXiv:0803.1319
    description: "arXiv identifier"
---

Bernhard Steffen and Armin Seyfried, "The repulsive force in continuous space models of
pedestrian movement", arXiv:0803.1319 (2008). Read in full from arXiv; its licence was not
checked, and no published version was found.

## What was read

- **The claim.** The functional form of the social force model "is not able to describe the
  full range of interactions correctly".
- **The target.** From the single-file fundamental diagram the authors fit
  v = 0.94x − 0.34, valid for spacings x from 0.36 m to 1.5 m. That is the
  d = 0.36 + 1.06v relation of Seyfried et al. 2005 solved for speed.
- **Distance alone fails.** A force that depends on distance only is either too strong for
  walking in file, or too weak to bring a head-on approach to a smooth stop. Adding a
  dependence on speed alone does not repair it. Looking about one second ahead, using
  x − v·s, does better.
- **Adding pair forces fails.** If the forces from everyone ahead add up, as in Helbing and
  Molnár, the pair force implied by the data is weak at close range and for x < 0.45 m points
  the wrong way, "absolutely contrary to common sense". So only the closest interaction should
  count.
- **Parameters depend on the situation**, so one set cannot be carried across scenarios.

## Defects

- **A preprint.** Short, unreviewed as far as found, with equations garbled in the text layer;
  the fitted relation was checked against the 2005 one.
- **Inverse argument.** It infers what a force would need to be; it does not run the
  original model and report its error.
