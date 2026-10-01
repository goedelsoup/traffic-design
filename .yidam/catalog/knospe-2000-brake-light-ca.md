---
name: Knospe 2000 — A cellular automaton for highway traffic with brake lights and anticipation
description: "Short paper extending the Nagel–Schreckenberg cellular automaton with slow-to-start, anticipation and brake-light rules on 1.5 m cells, and comparing its fundamental diagram, time-headway distributions and speed-gap curves with Neubert et al.'s single-vehicle loop data. Read in full from the arXiv preprint."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/cond-mat/0012204
    description: arXiv preprint cond-mat/0012204v1 (12 December 2000), as read
  - kind: url
    value: https://doi.org/10.1088/0305-4470/33/48/103
    description: publisher DOI
---

W. Knospe, L. Santen, A. Schadschneider and M. Schreckenberg, "Towards a realistic microscopic
description of highway traffic." *Journal of Physics A: Mathematical and General* 33(48)
(2000) L477–L485. Authors, title, journal, volume, issue and pages are from Crossref. The
arXiv preprint was read, not the journal typeset.

**What was read:**
- **Driving strategy** (p. 1): "(i) At large distances the cars move ... with their desired
  velocity vmax. (ii) At intermediate distances drivers react to velocity changes of the next
  vehicle downstream, i.e. to “brake lights”. (iii) At small distances the drivers adjust their
  velocity such that safe driving is possible. (iv) The acceleration is delayed for standing
  vehicles and directly after braking events."
- **Rules** (Equation 1, steps 0–4): a randomisation probability of p0 for a stopped car, pb
  when the leader's brake light is on within the horizon ts = min(v, h), and pd otherwise;
  acceleration by one cell per step unless a brake light is on within the horizon; braking to
  an effective gap that adds the leader's expected next move less gapsecurity; random braking;
  movement.
- **Discretisation** (p. 2): cells of 1.5 m, steps of 1 s, so speed comes in 5.4 km/h units;
  cars are 5 cells long.
- **Interaction horizon** (p. 2): published estimates of h are 6, 8, 9 and 11 s; the authors
  chose 6 s and found "correct results can only be obtained for h ≥ 6", that is 180 m at vmax.
- **Parameters** (Fig. 1 caption): "vmax = 108 km h−1 = 20 cells s−1, p = 0.1, p0 = 0.5, pb =
  0.94, gapsecurity = 7 and h = 6". Simulated on a single-lane ring of 50,000 cells, measured by
  a virtual loop with 1-minute averages.
- **Calibration** (p. 4): the free-flow slope sets vmax and p largely sets the maximum flow;
  "We used the value p0 = 0.5 which leads to an upstream velocity of a compact jam of
  approximately 12.75 km h−1. This velocity is also in accordance with empirical results"; the
  outflow of a jam is below the maximum free flow, which the simulation reproduces (Fig. 1
  inset).
- **Validation** (pp. 4–6): free, synchronised and stop-and-go states are told apart by the
  flow–density cross-covariance. In free flow "the statistical weight of these small
  time-headways is significantly underestimated"; adding 25% fast vehicles at 135 km/h
  recovers the peak. Congested states show peaks at 1 s and 2 s; the 1 s peak is the model's
  minimum headway. The speed–gap curve saturates in synchronised flow, set by pb.

**Defects noticed:**
- Agreement with data is judged by eye from figures; no error measure is given.
- The empirical data come from one study (Neubert et al. 1999, not read), on a two-lane road
  the authors simulate as one lane on a ring, without lane changes or on- and off-ramps.
- The jam speed and the free-flow speed are set by tuning p0 and vmax to the data, so their
  agreement is calibration, not prediction.
- Fig. 1's flow axis is labelled "veh/km"; flow is a rate, so this looks like a slip for veh/h.
- The comfortable acceleration claim compares 1.5 m/s² (one 5.4 km/h step per second) with
  "about ∼ 1 m s−2", calling it "slightly above".
