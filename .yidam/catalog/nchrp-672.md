---
name: NCHRP Report 672 — Roundabouts, 2nd edition
description: "Rodegerdts et al. 2010, Roundabouts — An Informational Guide; §4.2 and §4.5 (HCM 2010 entry capacity, control delay, queue, LOS), §6.7.1.2 fastest-path speed–radius relation and Appendix D read."
type: report
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://web.archive.org/web/2012id_/http://onlinepubs.trb.org/onlinepubs/nchrp/nchrp_rpt_672.pdf
    description: Wayback copy of the TRB PDF; the live URL redirects to an HTML page
---

L. Rodegerdts et al., *Roundabouts: An Informational Guide*, 2nd edition. NCHRP Report 672,
Transportation Research Board, 2010.

**What was read:** §4.2, §4.5.1–4.5.9 (to p.4-18), §6.7.1.2 and Appendix D.
- **Speed–radius relation** (p.6-57). "V = 3.4415R^0.3861, for e = + 0.02" (Eq. 6-1) and
  "V = 3.4614R^0.3673, for e = − 0.02" (Eq. 6-2), with V in mph and R in ft. These are "a
  simplified relationship between speed and radius … that incorporates the AASHTO relationship
  and side friction factors".
- **Basis** (p.D-3). Eq. D-1 is V = √(15R(e + f)). This is a design relation built from
  friction values, not fitted to measured speeds.
- **Limit** (p.6-57). It "may overpredict entry and exit speeds in cases where the path radius
  is large", because it ignores deceleration and acceleration.
- **Gap acceptance** (§4.2, p.4-3). "Drivers must yield the right-of-way to circulating
  vehicles and accept gaps in the circulating traffic stream. Therefore, the operational
  performance of a roundabout is directly influenced by traffic patterns and gap acceptance
  characteristics."
- **Capacity intercept** (§4.2.1, p.4-4). "The capacity of a roundabout entry decreases as the
  conflicting flow increases. In general, the primary conflicting flow is the circulating flow
  that passes directly in front of the subject entry." When the conflicting flow approaches zero, "the maximum entry
  flow is given by 3,600 seconds per hour divided by the follow-up headway … This defines the
  intercept of the capacity model."
- **Limits of the gap-acceptance model** (§4.2.1, p.4-4). "When both the entering and
  conflicting flow volumes are high, limited priority (where circulating traffic adjusts its
  headways to allow entering vehicles to enter), priority reversal (where entering traffic
  forces circulating traffic to yield), and other behaviors may occur, and a simplified
  gap-acceptance model may not give reliable results."
- **US capacities** (§4.2.1, pp.4-4 to 4-5).
  - "capacities measured in the United States have been generally lower than observed in other
    countries".
  - "Much of the data available at the time of publication of the 2010 HCM dates to 2003".
  - "It is therefore probable that capacities will increase over time as drivers become more
    familiar".
- **Geometry** (§4.2.2, p.4-5). "entries that are more perpendicular requiring slower speeds and
  thus longer headways". Also: "minor changes in geometry are masked by the large variation in
  behavior from driver to driver".
- **Basis of the HCM 2010 method** (§4.5, p.4-10): "a recent study of roundabout operations for
  U.S. conditions based on a study of 31 sites".
- **Passenger car equivalents** (Exhibit 4-5, p.4-11): passenger car 1.0, heavy vehicle 2.0,
  bicycle 0.5.
- **Entry capacity** (§4.5.2, pp.4-11 to 4-12). The capacities are "simple, empirical regression
  models", in pc/h, with vc the conflicting flow in pc/h:
  - One entry lane against one circulating lane: "ce,pce = 1,130e^(−1.0 × 10^−3 vc,pce)"
    (Eq. 4-3).
  - One-lane entry against two conflicting lanes: 1,130e^(−0.7 × 10^−3 vc,pce) (Eq. 4-4).
  - Right lane of a two-lane entry against two conflicting lanes: 1,130e^(−0.7 × 10^−3 vc,pce)
    (Eq. 4-5).
  - Left lane of the same: 1,130e^(−0.75 × 10^−3 vc,pce) (Eq. 4-6).
  - "Each of the capacity models given above reflects observations made at U.S. roundabouts in
    2003." Also: "local calibration of the capacity models is recommended".
  - Exhibit 4-6 marks with dashed lines the "portions of the curves that lie outside the range
    of observed field data".
- **Worked example** (Exhibit 4-3, pp.4-8 to 4-9): northbound entry flow "451 pc/h" and
  circulating flow "841 pc/h".
- **Pedestrians** (§4.5.4, p.4-13).
  - "under low vehicular conflicting flows, pedestrians can function effectively as additional
    conflicting vehicles and reduce the vehicular capacity of the entry".
  - "Under high vehicular conflicting flows, pedestrians typically pass between queued
    vehicles on entry, resulting in negligible additional impact".
  - The adjustment curves (Exhibits 4-7 and 4-8) "are based on the assumption that pedestrians
    have absolute priority".
- **Volume-to-capacity ratio** (§4.5.5, pp.4-14 to 4-15). The ratio is x = v/c (Eq. 4-9).
  "volume-to-capacity ratios in the range of 0.85 to 0.90 represent an approximate threshold
  for satisfactory operation". Beyond that, operation "enters a more unstable range in which
  conditions could deteriorate rapidly". Where the ratio is above 0.85, "it is encouraged to
  conduct additional sensitivity analysis to evaluate whether relatively small increments of
  additional volume have dramatic impacts on delay or queues".
- **Control delay** (§4.5.6, p.4-15). Eq. 4-10:
  d = 3,600/c + 900T[x − 1 + √((x − 1)² + (3,600/c)x/(450T))] + 5·min[x, 1].
  Here d is in s/veh, c in veh/h, and T is the analysis period in h. The model "assumes that
  there is no residual queue at the start of the analysis period".
- **Level of service** (Exhibit 4-9, p.4-16). Control delay of 0–10, >10–15, >15–25, >25–35,
  >35–50 and >50 s/veh gives LOS A to F. A lane with v/c > 1.0 is F. "The thresholds given in
  Exhibit 4-9 are the same as defined in the HCM for stop-controlled intersections."
- **Geometric delay** (§4.5.8, p.4-17): "not taken into consideration under typical HCM
  procedures".
- **95th-percentile queue** (§4.5.9, p.4-17). Eq. 4-13:
  Q95 = 900T[x − 1 + √((1 − x)² + (3,600/c)x/(150T))] × c/3,600, in vehicles.
  "The queue length calculated for each lane should be checked against available storage"
  (p.4-18).
