---
name: "Karamouzas, Skinner & Guy (2014) — Universal power law governing pedestrian interactions"
description: "Pair-distribution analysis of 1,500 pedestrian trajectories from four outdoor scenes and two laboratory bottleneck experiments, finding that how unlikely two walkers are to be on a given collision course depends on their projected time to collision, not their distance, with an inferred interaction energy E ∝ τ⁻² truncated at a few seconds; plus a force-based simulator built on that law. arXiv preprint with supplemental material, read in full."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/1412.1082v1
    description: arXiv preprint v1, 2 December 2014, main text and supplemental material, as read
  - kind: identifier
    value: doi:10.1103/PhysRevLett.113.238701
    description: Physical Review Letters 113(23), 238701, published 2 December 2014, per Crossref (the published version was not read)
---

Ioannis Karamouzas, Brian Skinner and Stephen J. Guy, "Universal Power Law Governing
Pedestrian Interactions", *Physical Review Letters* 113(23), 238701 (2014).
doi:10.1103/PhysRevLett.113.238701. Bibliographic details from Crossref; the arXiv v1 text was
read, and may differ from the published version.

## What was read

The main text and the supplemental material of arXiv:1412.1082v1.

- **Data (main text; Supplemental Table S1).** "one Outdoor dataset comprising 1,146
  trajectories of pedestrians in sparse-to-moderate outdoor settings, and one Bottleneck
  dataset with 354 trajectories of pedestrians in dense crowds passing through narrow
  bottlenecks." Table S1: two laboratory sets in Jülich, 176 and 178 pedestrians at 2.328 and
  2.665 per m²; a shopping street in Nicosia, 148 and 204 pedestrians at 0.206 and 0.267 per
  m²; a university campus in Tel Aviv, 434 at 0.391; outside the ETH main building in Zürich,
  360 at 0.148. "we collected 119,774 pairwise time-to-collision (τ ) samples from the Outdoor
  datasets and 177,672 samples from the Bottleneck datasets."
- **Time to collision.** "the duration of time for which two pedestrians could continue
  walking at their current velocities before colliding". Each walker is a disc: "we used a
  radius of 0.1 m, which results in less than ten total colliding pairs".
- **Distance does not describe the interaction; time to collision does (Fig. 1; Statistical
  Methods).** g(r) "has a significant dependence on the rate of approach, [F (2, 576) =
  27.811, P < 0.001]. However, for g(τ ), the pair distribution function does not vary for
  different values of v, [F (2, 510) = 0.143, P = 0.866]". g(τ) is also independent of
  relative orientation (Fig. S3A).
- **Energy from the pair distribution (Eq. 1).** "g(τ ) ∝ exp[−E(τ )/E0 ]", so "E(τ ) ∝ ln
  [1/g(τ )]". "This use of a Boltzmann-like relation between g(τ ) and E(τ ) amounts to an
  assumption that the systems being considered are at, or near, statistical equilibrium."
- **The power law (Fig. 2; Statistical Methods).** "E(τ ) ∝ 1/τ 2 over the interval where E
  is well-defined". "A linear fit of log E vs. log τ with bisquare weighting reveals an
  exponent of 2.05 ± 0.123 for the Outdoor dataset and 2.017 ± 0.192 for the Bottleneck
  dataset." Fits: "Bottleneck, R2 = 0.94; Outdoor, R2 = 0.92". Below about 200 ms the energy
  "saturates to a maximum value, likely as a consequence of finite human reaction times."
- **Range.** "We denote the maximum observed interaction range as t0 (Bottleneck: t0 ≈ 1.4 s;
  Outdoor: t0 ≈ 2.4 s)." The authors attribute the shorter range in dense crowds to screening
  by nearest neighbours, with the Bottleneck at "ρ = 2.5 m−2 , u = 0.55 m/s" and the Outdoor
  at "ρ = 0.27 m−2 , u = 0.86 m/s". "This estimate suggests that an appropriate value is τ0 ≈
  3 s, which is consistent with previous research demonstrating an interaction time horizon
  of 2 − 4 s".
- **The law (Eq. 2–3).** E(τ) = k τ⁻² e^(−τ/τ0), "Here, k is a constant that sets the units
  for energy", and the force is its negative spatial gradient, F = −∇r[k τ⁻² e^(−τ/τ0)].
- **Not on a collision course (Fig. S3B).** For pairs with undefined τ, "there is no
  interaction between non-colliding pedestrians once that are separated by more than 0.4 m"
  in the Bottleneck data; in the Outdoor data the repulsion "also appears only at r . 0.4 m"
  (the "." is the extraction of a less-than-or-similar sign), with a peak near 0.6 m the
  authors attribute to "small groups of pedestrians that walk next to each other".
- **Simulation (Simulation Results).** "the preferred walking speeds of the pedestrians were
  normally distributed with an average value of 1.3 ± 0.3 m/s". "In all simulations, we set
  k = 1.5 and τ0 = 3 s as the default parameter values". The simulator reproduced lane
  formation, arching and clogging at a doorway, zipping in bottlenecks and diagonal stripes
  where two groups cross (Fig. 3), and a speed–density relation "in good agreement with" the
  Weidmann relation (Fig. S4A). "simulations generated by distance-based interaction forces
  fail to show a dependence of E on τ".
- **Stated limit.** The law "may not be sufficient on its own to capture certain crowd
  phenomena, such as the shock waves and turbulent" flows "that have been reported to occur in
  extremely high density crowds".

## Defects noticed

- **Bottleneck width contradicts itself.** The supplement's text says "a bottleneck of width
  of 2.5 m or 1 m"; Table S1 describes the second set as "a 1.5 m wide bottleneck".
- **Density quoted inconsistently.** The main text gives the Bottleneck density as 2.5 per m²;
  Table S1 gives 2.328 and 2.665 for its two parts, and no combined value.
- **Figure references are crossed.** The supplement says distance-based simulations show a
  different g(r) "as shown in Fig. S4B", which is the energy plot; the g(r) panel is Fig.
  S5B. The Fig. S3 caption says "This, along with (B)" inside the description of (B).
- **Equilibrium is assumed.** The energy is read off g(τ) through a Boltzmann relation that
  holds only if the scenes are near statistical equilibrium; the justification is that
  density and speed are "essentially time-independent", not a test.
- **Small, few scenes.** Six recordings from four places, 1,500 trajectories in all, none of
  them a street crossing, a footway beside traffic or a mixed pedestrian–vehicle space.
- **τ0 is a bound, not a fit.** The 3 s is a "lower bound estimate" from the longest
  observed range, chosen to fit an earlier 2–4 s horizon; k is a free scale.
- **Energy units are arbitrary.** E is in "arb. units" normalised to E(1) = 1, so the force
  scale k = 1.5 in the simulator is not measured.
