---
name: "Liu, Gayah & Levin 2024 — A max pressure algorithm for traffic signals considering pedestrian queues"
description: "A decentralized max-pressure signal control that weighs pedestrian queues at crosswalks alongside vehicle queues, with a proof of maximum stability for both, tested in SUMO on a 5×5 grid against vehicle-only max pressure and a rule-based variant that serves pedestrians after a waiting-time threshold; read in full from arXiv."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/2406.19305v1
    description: arXiv preprint v1, 27 June 2024 (full PDF read)
  - kind: url
    value: https://doi.org/10.1016/j.trc.2024.104865
    description: published version, Transportation Research Part C 169, 104865 (2024)
---

H. Liu, V. V. Gayah and M. W. Levin, "A max pressure algorithm for traffic signals
considering pedestrian queues." *Transportation Research Part C: Emerging Technologies* 169,
104865 (2024). Bibliographic details from Crossref. The arXiv v1 copy was read; the
published version was not.

## What was read

The whole arXiv text.

- **Max pressure.** "More recently, max-pressure (MP) has become a very popular decentralized
  traffic signal control algorithm." It was first applied to signals "in (Varaiya, 2013)".
  Some MP algorithms have "no need for external demand information and maximum stability.
  The latter property indicates that the MP algorithm can accommodate any demand that can be
  served by an admissible control strategy." (§1.)
- **A practical objection.** Many MP algorithms "update phases at a fixed frequency in an
  arbitrary order, which could be a barrier for implementation since doing so may confuse
  travelers who expect regular cyclic structure." (§1.)
- **The gap.** "incorporating pedestrians into the MP control architecture has received very
  little attention in the research literature." The earlier rule-based method (Xu et al.,
  2023) gives a protected pedestrian phase "when the waiting time of the first-arrived
  pedestrian exceeds a predefined threshold value". It "did not consider the yielding
  behavior of right-turn vehicles to pedestrians during permissive phases". (§1.)
- **The algorithm (PQ-MP).** At each update the controller should "measure the number of
  vehicles of all vehicle movements and the number of pedestrians at each pedestrian node".
  "At each intersection, the phase with the maximum pressure is activated for the next time
  step". (§3.1, steps 1 and 4.) Turning vehicles that cross a served crosswalk lose
  capacity: "the portion of a time step that is required to serve the associated pedestrian
  cross movement cannot be utilized by the right-turn vehicle movement". (§3.1.) A
  coefficient "0 < λ < 1" scales the pedestrian term. (§3.1.)
- **The claim proved.** "we proved that PQ-MP has the maximum stability property, which
  ensures the maximization of the combined vehicle and pedestrian throughput." (§5.)
- **Simulation set-up (§4.1).** "A 5×5 uniform grid network of two-way streets". "The length
  for all links is 300 m. The speed limit for vehicles on all links is 15 m/s, and the
  average pedestrian travel speed is 1.3 m/s." There are "11 admissible phases in total". The
  update step "is 20 s". "the minimum pedestrian green time is equal to 18.76 s". Vehicle
  demand: "{400, 500, 600, 700} veh/h/entry link". "The simulation time is 2 hours, and the
  second hour serves as a cool down period with zero demand." "each simulation was run for
  10 different starting seeds."
- **Vehicle-only MP fails.** "Q-MP can stabilize vehicle demands under 500 veh/h/entry link.
  Once the vehicle demand exceeds 600 veh/h/entry link, the number of vehicles continues to
  increase". (§4.3.1.) In Q-MP the pedestrian movements "will always be activated as well,
  and the right-turn vehicles need to yield to pedestrians." (§4.2.)
- **The trade-off in the pedestrian weight.** "when the entry demand is 600 veh/h/entry
  link, only the coefficients less than 0.002 can stabilize the network. When the vehicle
  demand reaches 700 veh/h/entry link, the network cannot be stabilized by any of the
  examined coefficients." The rule-based model "can even stabilize the vehicle demand of 700
  veh/h/entry link if the threshold is larger than 60 s." (§4.3.1.)
- **Pedestrian waiting under the rule.** "the threshold can be regarded as an approximation
  of the largest delay that can be incurred by a pedestrian at an intersection." (§4.3.2.)
- **Person delay.** With an occupancy of "1.3 pax/veh", "the person delay from PQ-MP is lower
  than the delay from the rule-based model under all tested vehicle demand levels". "the
  PQ-MP can reduce the total person delay by 114 hours when the vehicle demand is 400
  veh/h/entry link." The reduction "reaches 20 hours when the vehicle demand is equal to 700
  veh/h/entry link." Against Q-MP, "both models increase the pedestrian delay". (§4.3.2.)
- **Counting pedestrians.** Accurate pedestrian queues are "difficult or even impossible to
  meet under the available infrastructures at most intersections". With measurement error,
  PQ-MP "still outperforms the rule-based model when the vehicle demand is not extremely
  large." (§4.3.4, §5.)

## Defects noticed

- **Simulation only.** One symmetric grid in SUMO; no field trial.
- **The chosen coefficient is reported two ways.** The text says "the coefficient of 0.0006
  and threshold of 80 s generate the lowest person delay". The legends of Figures 9 and 10
  read "PQ-MP = 0.006". 0.0006 is not among the tested values listed in §4.2, so 0.006 is
  probably meant.
- **Pedestrian demand is given only as probabilities.** Each origin–destination pair has a
  generation probability of 0.6 or 0.3. No pedestrian flow in persons per hour is stated.
- **Delays read from figures.** Apart from the 114 h and 20 h differences, the delay results
  are plotted, not tabulated, and were not read off here.
- **Right-hand traffic.** The turn that yields to the crosswalk is the right turn; in
  left-hand traffic it would be the left turn.
