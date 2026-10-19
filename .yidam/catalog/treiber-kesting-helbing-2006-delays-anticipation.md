---
name: Treiber, Kesting and Helbing 2006 — delays, inaccuracies and anticipation in microscopic traffic models
description: "Physica A 360:71–88; the human driver model (HDM), which adds a reaction time, estimation errors and anticipation of several vehicles ahead to car-following models such as the IDM, and finds that anticipation largely offsets the destabilising effect of reaction times; arXiv v3 read in full."
type: paper
obtained: true
retrieved: 2026-10-19
location:
  - kind: url
    value: https://arxiv.org/abs/cond-mat/0404736
    description: arXiv preprint v3, 3 May 2005, 22 pages, as read
  - kind: url
    value: https://doi.org/10.1016/j.physa.2005.05.001
    description: published version (not read)
---

Martin Treiber, Arne Kesting and Dirk Helbing, "Delays, inaccuracies and anticipation in
microscopic traffic models." *Physica A* 360, 71–88, 2006. Authors, title, journal, volume,
pages and DOI are from Crossref.

**What was read:** the whole arXiv v3 preprint. It is not the version of record.

## The model (§2)

- **Reaction time.** "A reaction time T′ is implemented simply by evaluating the right-hand side
  of Eq. (1) at time t − T′", with linear interpolation between update steps (Eq. 2); "all
  input stimuli sα, vα, and ∆vα are evaluated at the delayed time."
- **Reaction time is not headway.** "While the time headway T is a characteristic parameter of
  the driving style, the reaction time T′ is essentially a physiological parameter and,
  consequently, at most weakly correlated with T." The update step is a third thing: "an
  update time step of 2 s has about the same effect as a reaction time of 1 s while the results
  are essentially identical for any update time step below 0.2 s."
- **Anticipation.** Temporal anticipation extrapolates the delayed gap at constant speed and the
  own speed at constant acceleration (Eqs. 9–11). Spatial anticipation sums IDM interaction
  terms over the na vehicles ahead (Eq. 13), with s0 and T rescaled by γ = (Σ 1/α²)^½ so that
  the equilibrium is unchanged (Eqs. 18–20).
- **Table 1.** Reaction time 0–2.0 s, na 1–7, Vs 5%, rc 0.01/s, error correlation time 20 s;
  IDM v0 = 128 km/h, T = 1.1 s, a = 1 m/s², b = 1.5 m/s², s0 = 2 m unless stated.

## Results (§3)

- **Platoon protocol (§3.1).** 100 vehicles behind a lead that "drives at vlead = 15.34 m/s for
  the first 1000 s before it decelerates with −0.7 m/s² to 14.0 m/s", until 2500 s; v0 = 32 m/s,
  T = 1.5 s, a = 1, b = 1.5, s0 = 2 m, ∆t = 0.1 s, equilibrium gap 25.7 m, no fluctuations.
  Stable means "|v̇α(t)| < 2 m/s² at all times … and additionally |v̇α(t)| < 0.01 m/s² for all
  vehicles towards the end"; a crash is any gap below zero; anything else is oscillatory.
- **Thresholds.** "For na = 1 … a platoon of 100 vehicles is stable for reaction times of up to
  T′c1 = 0.8 s." With na = 5, "T′c1 = 1.3 s", and crashes only above "T′c2 = 1.8 s", which "is
  larger than the equilibrium time headway se/vlead = 1.68 s". The na = 1 crash threshold is
  shown in Fig. 1(a) only, not stated in the text.
- **Bottleneck (§3.2).** Increasing na from 1 to 6 increases stability "drastically", with no
  further change above 6; "Increasing the reaction time T′ destabilizes traffic and finally
  leads to crashes."
- **Summary.** "the destabilizing effects of finite reaction times can be compensated to a large
  extent by spatial and temporal anticipation such that the resulting stability and dynamics
  are similar to the case of the IDM with zero anticipation and reaction time." The authors add
  that the simple models, including the IDM, "produce unrealistic dynamics and crashes when
  simulating these models with realistic reaction times (of the order of 1 s)".

## Defects

- **Reaction times asserted, not measured.** The paper puts typical reaction times near the
  0.9–1 s most probable freeway headway, citing a review, and calls 0.3 s headways below "the
  reaction time of even a very attentive driver by a factor of at least 2-3". [verified] No
  reaction time is fitted to trajectory data. [verified]
- **One parameter set per experiment.** The platoon thresholds are for one IDM set at one speed.
  [verified] How they move with a, b or T is not reported. [verified]
- **The na = 1 crash threshold** is readable only from Fig. 1(a), whose extracted text is
  garbled; it is not taken from here. [verified]
