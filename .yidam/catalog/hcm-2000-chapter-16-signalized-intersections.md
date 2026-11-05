---
name: "Highway Capacity Manual 2000, Chapter 16 — Signalized Intersections"
description: "TRB's HCM 2000 signalized-intersection methodology, read for its lane grouping, its lane utilization factor and Appendix D, which adopts the FHWA conflict-zone occupancy procedure for the pedestrian-bicycle saturation flow factors f_Rpb and f_Lpb as Equations D16-1 to D16-12. Read from a municipal copy of the chapter."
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
- **Worked examples** (Appendix worksheets). The supplemental worksheet computes OCC_pedu and
  OCC_r row by row; one example's right turn gives f_Rpb 0.958, others 0.99 and above.
