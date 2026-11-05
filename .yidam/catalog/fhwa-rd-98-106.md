---
name: "FHWA-RD-98-106 — Capacity Analysis of Pedestrian and Bicycle Facilities: Recommended Procedures for the Signalized Intersections chapter of the HCM"
description: "Rouphail, Hummer, Milazzo and Allen's conflict-zone occupancy procedure for the effect of pedestrians and bicycles on permitted turns at signals — occupancy from pedestrian flow per hour of green, a relevant occupancy after opposing vehicles or bicycles, a turning adjustment by receiving lanes, and the lane-group factors f_Rpb and f_Lpb — with the field effort behind it at nine US intersections in 1995–96. Read in full from FHWA's HTML edition."
type: report
obtained: true
retrieved: 2026-11-05
location:
  - kind: url
    value: https://www.fhwa.dot.gov/publications/research/safety/pedbike/98106/index.cfm
    description: "FHWA HTML edition, archived publication; pages intro, background, research, chapter4, chapter4_2, chapter5, chapter6 and chapter7 read (pages chapter1–3 and appendices return nothing)"
---

N. M. Rouphail, J. E. Hummer, J. S. Milazzo II and D. P. Allen, *Capacity Analysis of
Pedestrian and Bicycle Facilities: Recommended Procedures for the "Signalized Intersections"
Chapter of the Highway Capacity Manual*. Federal Highway Administration, February 1998.
The pages carry the number FHWA-HRT-98-106 in their header; the authors are taken from the
report's own reference list (chapter 7), which cites the companion reports under the same
four names. The journal version, Milazzo, Rouphail, Hummer and Allen, "Effect of Pedestrians
on Capacity of Signalized Intersections", *Transportation Research Record* 1646 (1998)
37–46, doi:10.3141/1646-05, was not read.

## What was read

- **Data** (chapter 3). Pedestrian sites in Atlanta, Chicago and Washington, D.C. (July
  1995) and Eugene and Portland, Oregon (March 1996); bicycle sites in Davis, Eugene and
  Gainesville (1996). "A total of nine intersections were used for pedestrian data
  collection." Sites were sought with "a significant volume of both pedestrians and turning
  vehicles, but with limited opposing traffic ... and permitted phasing"; CBDs "provided the
  most likely sources". Table 1: eight of the nine are CBD sites, cycles 56–105 s, g/C
  0.20–1.00. "A total of 935 cycles where pedestrians crossed without substantial vehicular
  interference across 8 sites were observed for the development of the pedestrian
  volume-conflict zone occupancy model. In addition, a total of 266 queues of 5 or more
  vehicles across 8 sites were observed for development of the model relating conflict zone
  occupancy to saturation flow." The spreadsheet "also used the event information to develop
  a time profile of occupancy over the green phase." That profile is not reported in the
  pages read; "Milazzo II (1996) provides more detailed information".
- **The conflict zone** (chapter 3, Figure 5). "The problem was considered from the
  perspective of the turning driver. Under permitted phasing, she is searching for a usable
  gap in the nonmotorized traffic stream". The driver asks "Is there a space open now for me
  to execute my turn?", not "Is the entire crosswalk free of pedestrians?". "In general, a
  pedestrian cannot occupy a conflict zone at the same time as a vehicle, except under low
  speeds and at least one aggressive user." Phase three needed queued permitted turns meeting
  only non-motorized users; none could be found for left turns from a two-way street, so
  "sites at which queued, turning traffic from a one-way street interacted with nonmotorized
  users ... were employed." Phase two for left turns is "a theoretical model"; "no data
  collection was performed related to phase two."
- **Procedure** (§4.2). V_pedg = V_ped·(C/g_p), V_pedg < 5000. OCC_pedg = V_pedg/2000 up to
  1000 p/h green; 0.4 + V_pedg/10,000 from 1000 to 5000 (Table 4: 0.50 at 1000, 0.90 at
  5000). For a right turn with bicycles, OCC_bikeg = 0.02 + V_bikeg/2700 and OCC_r = OCC_pedg +
  OCC_bikeg − OCC_pedg·OCC_bikeg. For a left turn from a two-way street: "If gq > gp Then fLpb
  = 1.0"; otherwise OCC_pedu = OCC_pedg·(1 − 0.5(g_q/g_p)) and OCC_r = OCC_pedu·e^−(5/3600)V_o,
  "the probability that opposing vehicles do not screen the conflict zone". Where N_rec ≤
  N_turn, "Vehicles cannot maneuver around pedestrians or bicycles, and the adjustment is
  logically the proportion of time the conflict zone is unoccupied": A_pbT = 1 − OCC_r. Where
  N_rec > N_turn, vehicles "may have opportunities to maneuver around", and A_pbT = 1 −
  0.6·OCC_r. f_Rpb = 1.0 − P_RT(1 − A_pbT)(1 − P_RTA); f_Lpb = 1.0 − P_LT(1 − A_pbT)(1 −
  P_LTA); Tables 9–10 bound f_Rpb ≥ 0.03 and f_Lpb ≥ 0.10. No derivation is given for the
  0.5 in OCC_pedu or the 0.6 in A_pbT.
- **Inputs** (chapter 4, Table 2). Pedestrian volume is to "ignore those pedestrians who cross
  against the green"; g_p is WALK plus flashing DON'T WALK, extended "if numerous pedestrians
  crossing the street after the conclusion of the flashing DON'T WALK conflict with turning
  vehicles". The effective numbers of turning and receiving lanes are those "actually used".
- **Examples** (chapter 5). With g_p = g = 30 s and C = 60 s, 500 pedestrians/h gives
  f_Rpb 0.50 and a right-turn capacity of 291 vehicles/h; adding 175 bicycles/h gives 0.43
  and 247. A single left-turn lane at 1000 pedestrians/h and 600 opposing vehicles/h gives
  f_Lpb 0.78 with one receiving lane and 0.87 with two.
- **Comparison** (§4.2, Figure 11; chapter 2, Figure 4). Existing right-turn pedestrian
  factors differed by more than 0.5 between Zegeer's method and Edmonton's model "across all
  pedestrian volumes". The proposed curve for more than one net lane is "virtually the same"
  as the 1994 HCM up to about 500 pedestrians/h and well below its effect beyond.
- **Recommendations** (chapter 6). Include f_Rpb and f_Lpb in the HCM, and reduce f_RT to the
  radius alone, 1.0 − 0.15·P_RT (Table 11).
