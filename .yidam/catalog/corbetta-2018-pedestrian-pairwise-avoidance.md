---
name: "Corbetta, Meeusen, Lee, Benzi & Toschi 2018 — Physics-based modeling and data representation of pedestrian pairwise interactions"
description: "Six months of overhead-sensor pedestrian tracking on the main walkway of Eindhoven train station, about 5 million trajectories, used to select pairs of pedestrians meeting head-on in otherwise empty conditions and to fit a Langevin model with social and contact-avoidance forces acting on an intended path; arXiv preprint v1 read in full."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/1808.02466v1
    description: arXiv preprint v1, 7 August 2018, 18 pages, as read
  - kind: url
    value: https://doi.org/10.1103/PhysRevE.98.062310
    description: published version (not read; the publisher's site refused automated access)
---

A. Corbetta, J. A. Meeusen, C. Lee, R. Benzi and F. Toschi, "Physics-based modeling and data
representation of pedestrian pairwise interactions", arXiv:1808.02466v1 [physics.soc-ph],
7 August 2018. Details from the preprint's title page. Per Crossref, it was published as
"Physics-based modeling and data representation of pairwise interactions among pedestrians",
*Physical Review E* 98, 062310 (14 December 2018). The published version was not read and may
differ from the preprint. Page numbers below are those of the preprint PDF.

## What was read

The whole preprint, pp. 1–18; the appendices were skimmed.

- **Data (p. 3).** "collected in the period October 2014 – March 2015 through a 24/7
  real-life campaign at Eindhoven train station", in "the initial section of the main walkway
  of the station". The walkway carries "co-flows and counter-flows with density ranging from
  extremely low (one pedestrian in the entire walkway at night time) to high during the
  morning peak commute times". "we collected about 100 000 trajectories per day and
  approximately 5 millions in total." Four overhead Kinect sensors at 15 frames per second; the
  entrance hall "leads to a 70 m long tunnel" (Fig. 2 caption).
- **Which pairs count (pp. 6–7).** A pedestrian q is taken to influence p if they come within
  dm = 2.4 m, or within a transversal distance dy,m = 0.8 m (Table II). Pairs are kept when
  "1. the walking directions of the two pedestrians are opposite; 2. the two pedestrian
  initially faced each other", and no one else interacts with either. "As here we restrict to
  freeflow conditions and to one-to-one interactions, analyses based on metric arguments appear
  sufficient." (p. 7.)
- **Undisturbed walking (pp. 8–9).** "most likely people walk with speed fluctuating around
  1.29 m/s. Moreover, about 4 % of the pedestrians run across the walkway".
- **Avoidance (p. 11).** "The scatter plots in Fig. 10-12 include data from 9089 avoidance
  events (i.e. pairs of pedestrians)". Lateral distance when side by side, ⟨|∆ys|⟩ens ≈ 0.75 m
  for initial lateral distance |∆yi| → 0 (Eq. 20). The expected relaxation of side-by-side
  distance towards the initial distance is seen only for |∆yi| below 1.4 m; beyond that the
  average lies slightly below the diagonal, which the authors put down partly to "false
  positive and false negative cases" in the pair selection.
- **After passing (p. 12).** The lateral distance at exit equals the side-by-side distance
  when |∆ys| is above 0.8 m. For "very close passing distances (observed very rarely), we
  measure a small tendency to increase the transversal distance in the post-interaction
  stage."
- **Speed (p. 12).** "Around the time instance ts of minimum distance (Fig. 9(ii)) speed is
  temporarily adjusted and reduced from the undisturbed flow regime". The size of the
  reduction is shown only as distributions (Fig. 13).
- **Bumps (p. 12).** "As a rare event, two persons can “bump” into each other, having their
  minimum distance min(d) becoming comparable to their diameter." Measured and simulated
  cumulative counts agree, "with about 40 cases recorded in both cases for min(d) ≤ 0.5 m."
- **Discussion (p. 14).** "Should pedestrians be in possible collision (initial transversal
  distance below 1.4 m), their intended paths are deflected, such that when passing by one
  another the mutual distance is no lower than 0.75 m. After the moment the passing occurs, no
  further modifications in intended paths were recorded."

## Defects noticed

- **An average stated as a minimum.** The Discussion says the passing distance "is no lower
  than 0.75 m" (p. 14), but 0.75 m is the ensemble mean as the initial offset goes to zero
  (p. 11), and the paper itself records about 40 passes at 0.5 m or less (p. 12).
- **No denominator for the bumps.** The about 40 cases are read off a cumulative curve
  (Fig. 13(C)); the text does not say they are out of the 9089 pairs.
- **No side preference reported.** Distances are analysed as absolute values |∆y|, so whether
  pedestrians pass keeping to one side cannot be read from the paper.
- **Speed reduction not quantified.** The paper shows speed distributions around the passing
  moment but gives no number for the drop.
- **Selection at the edges.** The authors say false positives and negatives in the pair
  selection bend the curve beyond 1.4 m (p. 11), so the 1.4 m range is partly a property of
  the selection rule (dy,m = 0.8 m, dm = 2.4 m).
- **One site, low density.** All pairs come from one Dutch station walkway in near-empty
  conditions; the authors restrict the work to "freeflow conditions and to one-to-one
  interactions" (p. 7).
