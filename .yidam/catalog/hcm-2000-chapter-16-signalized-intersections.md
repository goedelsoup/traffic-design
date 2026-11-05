---
name: "Highway Capacity Manual 2000, Chapter 16 — Signalized Intersections"
description: "TRB's HCM 2000 signalized-intersection methodology, read for its lane grouping, its lane utilization factor, its control delay with uniform and incremental terms, arrival types and the progression adjustment factor, and Appendix D, which adopts the FHWA conflict-zone occupancy procedure for the pedestrian-bicycle saturation flow factors f_Rpb and f_Lpb as Equations D16-1 to D16-12. Read from a municipal copy of the chapter."
type: standard
obtained: true
retrieved: 2026-11-05
location:
  - kind: url
    value: https://content.civicplus.com/api/assets/ma-harwich/66fec0ac-2f88-4eb6-974b-7b42d95d845d?cache=1800
    description: "Copy of the chapter hosted by the Town of Harwich, Massachusetts, 178 pages, as read (sha256 af83675e744058c6…); not a TRB distribution"
---

Transportation Research Board, *Highway Capacity Manual 2000*, Chapter 16, "Signalized
Intersections". National Research Council, Washington, D.C. Title and pagination are from the
page headers of the copy read. The copy's provenance is the municipality that hosts it, so
its fidelity to the printed manual is taken on trust.

## What was read

- **Lane grouping** (p. 16-6). "When two or more lanes are included in a lane group for
  analysis purposes, all subsequent computations treat these lanes as a single entity." On
  approaches with exclusive turn lanes, "all other lanes on the approach would generally be
  included in a single lane group". A shared lane whose left-turn proportion computes to 1.0
  "must be considered a de facto left-turn lane".
- **Lane utilization** (pp. 16-11–16-12, Eq. 16-5). f_LU = v_g/(v_g1·N), from the busiest lane
  in the group; it covers "the prepositioning of traffic within a lane group for heavy
  turning movements".
- **Saturation flow** (Eq. 16-4). s = s_o N f_w f_HV f_g f_p f_bb f_a f_LU f_LT f_RT f_Lpb f_Rpb.
  The right-turn factor f_RT is "primarily intended to reflect the effect of geometry", with
  "a separate pedestrian and bicycle blockage factor" for the conflicting crosswalk
  (p. 16-12).
- **Appendix D** (pp. 16-135–16-138). Equations D16-1 to D16-12 restate the FHWA procedure:
  v_pedg = v_ped(C/g_p), v_pedg ≤ 5000 (D16-1); OCC_pedg = v_pedg/2000 for v_pedg ≤ 1000, and
  0.4 + v_pedg/10,000 for 1000 < v_pedg ≤ 5000 (D16-2); OCC_bicg = 0.02 + v_bicg/2700 (D16-5);
  "If g_q ≥ g_p, then f_Lpb = 1.0, and the procedure ends here because the opposing queue
  consumes the entire pedestrian green time"; OCC_pedu = OCC_pedg[1 − 0.5(g_q/g_p)] (D16-7);
  OCC_r = OCC_pedu·e^−(5/3600)v_o (D16-8), "a function of the probability of accepted gap
  availability"; A_pbT = 1 − OCC_r where N_rec = N_turn (D16-9) and 1 − 0.6(OCC_r) where
  N_rec > N_turn (D16-10), turning vehicles then being "more likely" to "maneuver around
  pedestrians or bicycles"; f_Rpb = 1.0 − P_RT(1 − A_pbT)(1 − P_RTA) (D16-11) and f_Lpb = 1.0 −
  P_LT(1 − A_pbT)(1 − P_LTA) (D16-12). N_turn and N_rec "should be determined from field
  observation rather than on the basis of intersection striping". If g_p is unknown it "may
  be assumed to be equal to g". The appendix gives no derivation of the 0.5 or the 0.6, and
  no profile of occupancy over the green.
- **Inputs** (pp. 16-3–16-4, 16-10). Flow rates are for "the 15-min analysis period, which is
  the duration of the typical analysis period (T = 0.25)"; where v/c exceeds about 0.9 and the
  flow holds longer, that longer time "should be used as the analysis period". The base
  saturation flow is "usually 1,900 passenger cars per hour per lane". Capacity is
  c_i = s_i(g_i/C) (Eq. 16-6) and X_i = v_i/c_i (Eq. 16-7).
- **Arrival type** (pp. 16-4–16-5, Exhibit 16-4, Eq. 16-1). Six arrival types, from AT 1, a
  "dense platoon containing over 80 percent of the lane group volume, arriving at the start of
  the red phase", through AT 3, "random arrivals in which the main platoon contains less than
  40 percent", representative of "isolated and noninterconnected signalized intersections", to
  AT 5, over 80% "arriving at the start of the green phase", and AT 6, "exceptional
  progression". The platoon ratio is R_p = P/(g_i/C), P the proportion of vehicles arriving
  during green; "there are no definitive parameters to precisely quantify arrival type".
- **Control delay** (pp. 16-19–16-22, Eqs. 16-9 to 16-12, Exhibits 16-11 to 16-13).
  d = d1(PF) + d2 + d3. d1 = 0.5C(1 − g/C)²/[1 − min(1, X)(g/C)], "assuming uniform arrivals,
  stable flow, and no initial queue", "based on the first term of Webster's delay formulation"
  (ref. 7, Webster and Cobbe, *Traffic Signals*, HMSO, not read). PF = (1 − P)f_PA/(1 − g/C),
  applied to d1 only, for "all coordinated lane groups, including both pretimed control and
  nonactuated lane groups in semiactuated control systems"; Exhibit 16-11 gives default R_p
  0.333, 0.667, 1.000, 1.333, 1.667, 2.000 and Exhibit 16-12 f_PA 1.00, 0.93, 1.00, 1.15, 1.00,
  1.00 for AT 1–6, with PF at most 1.0 for AT 3–6. Arrival Type 4 is the base for coordinated
  lane groups "(except left turns)", Arrival Type 3 for "all uncoordinated lane groups" and
  usually for coordinated left turns. d2 = 900T[(X − 1) + √((X − 1)² + 8kIX/(cT))], for
  "nonuniform arrivals and temporary cycle failures ... as well as ... sustained periods of
  oversaturation", "valid for all values of X"; k = 0.50 for pretimed signals, "based on a
  queuing process with random arrivals and uniform service time"; I, the upstream filtering
  or metering factor, is 1.0 for an isolated intersection and otherwise from Chapter 15, not
  read. d3, for an initial queue, is in Appendix F, not read. No field data are given for any
  of these equations in the sections read.
- **Worked examples** (Appendix worksheets). The supplemental worksheet computes OCC_pedu and
  OCC_r row by row; one example's right turn gives f_Rpb 0.958, others 0.99 and above.
