---
name: "Fambro, Messer and Andersen 1977 — Estimation of Unprotected Left-Turn Capacity at Signalized Intersections"
description: "A model of the capacity of a left turn with no protected phase at a pretimed signal: the time left after the longest opposing queue clears, times the free-flow capacity across random opposing traffic, with a 4.5 s critical gap and a 2.5 s turn headway measured at Texas intersections in 1974–75. Read in full from the TRB PDF."
type: paper
obtained: true
retrieved: 2026-10-21
location:
  - kind: url
    value: https://onlinepubs.trb.org/Onlinepubs/trr/1977/644/644-022.pdf
    description: "TRB online publications, Transportation Research Record 644, paper 22, pp. 113–119, scanned PDF as read (sha256 a55ad405…)"
---

D. B. Fambro, C. J. Messer and D. A. Andersen, "Estimation of Unprotected Left-Turn Capacity
at Signalized Intersections." *Transportation Research Record* 644 (1977) 113–119. Texas
Transportation Institute, Texas A&M University. Authors, title and pages are from the scan's
title block and page headers. The PDF's first page is the end of the paper before it.

## What was read

- **Scope** (abstract). A model "to calculate the unprotected left-turn capacity of a pretimed
  signalized intersection", with parameters "determined from field studies conducted in
  several Texas cities", for approaches with and without exclusive turn lanes. "Opposing
  volumes ranged from 200 to 1000 automobiles/h in one, two, or three lanes."
- **The model** (pp. 114–115). Q_L = (T_A/C)·Q_L-H (Eq. 1): the capacity per hour is the
  share of the cycle open to turning times the capacity across free-flowing opposing traffic.
  - T_A = G + Y − L1 − L2 − Tq (Eq. 3), where L1 is the part of the yellow not used by
    through traffic and L2 the lost time at the start of green.
  - Tq = [P·Q1·(L1 + R + L2)]/(S1 − P·Q1) (Eq. 2), the time for the longest opposing lane's
    queue to clear, with S1 = 1,750 automobiles per lane-hour.
  - P, the share of opposing traffic in the busiest lane, is 0.55 + 0.45e^(−0.18m) for two
    lanes and 0.40 + 0.60e^(−0.13m) for three, m being the opposing arrivals per cycle,
    Q1·C/3,600. These were "estimated" from Bellis's 55/45 and 40/35/25 at capacity and a
    100/0 split for one arrival.
  - Q_L-H = Q1·exp(−q1·T0)/[1 − exp(−q1·H)] (Eq. 4), Drew's equation, with q1 the opposing
    flow per second, T0 the critical gap and H the turn headway. Opposing arrivals are
    taken as random, so gaps are negative exponential.
  - A floor of 1.6 left turns per cycle, (1.6 × 3,600)/C (Eq. 20), is taken when it is
    larger.
- **Critical gap** (pp. 115–116). It is "that gap for which an equal percentage of turning
  traffic will accept a smaller gap as will reject a larger one". "Of the six intersections
  that had left-turn lanes, usable critical gap data were collected for three. The largest
  gap rejected and the smallest gap accepted for each left-turning vehicle were recorded."
  The cumulative curves "intersect at a value approximating the critical gap" (Figure 3).
  "Based on these results, a value for the critical gap of 4.5 s was selected as a reasonable
  value". The number of drivers behind Figure 3 is not stated.
- **Turn headway** (p. 116). Time between successive left turners going through the same gap,
  from cycles where more than one did. With left-turn lanes: Fifteenth at Congress 15
  headways, 2.71 s; Texas Avenue at Coulter 29, 2.79; Hammerly at Gessner 111, 2.60; Montrose
  at Alabama 10, 2.44; Montrose at Richmond 146, 2.31; total 311, 2.48 s. Without: First at
  Oltorf 10, 2.56; College at Dodge 20, 2.72; College at Carson 5, 2.32; total 35, 2.62 s.
  "values of 2.5 s for headways at intersections with left-turn lanes and 2.6 s for headways
  at intersections without left-turn lanes would be appropriate" (p. 117).
- **Sites** (Tables 1–2). Twelve intersections in Austin, Bryan and Houston, six with and six
  without separate left-turn lanes, filmed on videotape from October 1974 to July 1975.
- **Worked example** (pp. 115–116). Two opposing lanes at Q1 = 600, C = 70 s, G = 28, Y = 3,
  R = 39, L1 + L2 = 4, T0 = 4.5, H = 2.5: P = 0.605, Tq = 11.25 s, T_A = 15.75 s,
  Q_L-H = 832, Q_L = 187 vehicles/h, against a floor of 82.
- **Turning before the opposing queue starts** (Tables 4–5). With left-turn lanes, 5 vehicles
  turned before the opposing queue moved, in 224 cycles with a left turner at the head of the
  queue; without, 12 in 178.
- **Turns on yellow and red** (Tables 6–7). Cycles with left turns on yellow, on red or on
  both, per site. How the 1.6 floor follows from them was not read.

## Defects noticed

- **The critical gap was chosen, not fitted.** "selected as a reasonable value" from curves at
  three sites, with no count of drivers and no spread given.
- **Pretimed signals and Texas drivers of 1974–75.** Opposing flow is assumed random after
  the queue clears, which a nearby signal upstream would break.
- **Automobiles only.** Opposing flows are in automobiles per hour, with no treatment of
  trucks, motorcycles or bicycles, and none of pedestrians in the turner's path.
- **Scan quality.** The table rows in the text layer are scrambled. The headway and gap
  figures above were read from the page images.
