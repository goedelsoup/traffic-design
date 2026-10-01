---
name: FHWA-HRT-08-051 — Surrogate Safety Assessment Model and Validation
description: FHWA final report (Gettman, Pu, Sayed, Shelby, June 2008) defining SSAM's conflict measures and thresholds and comparing simulated conflicts with crash records at 83 British Columbia intersections; definitions, field validation and conclusions read.
type: report
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.fhwa.dot.gov/publications/research/safety/08051/08051.pdf
    description: FHWA PDF (read)
---

D. Gettman, L. Pu, T. Sayed and S. Shelby, *Surrogate Safety Assessment Model and Validation:
Final Report*, FHWA-HRT-08-051. Siemens Energy & Automation for FHWA, June 2008.

**What was read:** front matter, Chapter 2 (pp.9–24), Chapter 4 (pp.125–152) and Chapter 6
(pp.269–272), by printed page numbers.

**Definitions** (p.23)
- "TTC is the minimum time-to-collision value observed during the conflict."
- "PET is the minimum post-encroachment time observed during the conflict.
  Post-encroachment time is the time between when the first vehicle last occupied a position
  and the time when the second vehicle subsequently arrived to the same position. A value of
  zero indicates a collision."

**Conflict types** (p.24). "The type is classified as a rear-end conflict if ||ConflictAngle||
< 30 °, a crossing conflict if ||ConflictAngle|| > 85 °, or otherwise a lane-changing
conflict."

**Thresholds**
- "SSAM utilizes a default TTC value of 1.5 seconds, as suggested in previous research"
  (pp.10–11). Use of a PET threshold "is attributed to research by Hyden".
- "Conflicts with TTC values larger than 1.5 seconds are not generally considered in the
  safety community to be "severe" enough events for recording in a traditional field conflict
  study" (p.15).
- In the field validation, "TTC and PET values used were 1.5 seconds and 5.0 seconds,
  respectively" (p.141).

**Field validation** (Chapter 4)
- "83 field sites—all four-leg, signalized intersections—were assessed with SSAM, and the
  results were compared to actual crash histories" (p.125). The sites were in British
  Columbia, with insurance-claim crash records. Conflicts were simulated in VISSIM at AM peak
  volumes.
- Ranking simulated total conflicts against crashes gave a Spearman ρ of 0.463; ranking
  traffic volume against crashes gave 0.788 (p.142).
- For rear-end events, the ranking comparison "was 0.473"; volume against crashes gave 0.798
  (p.144).
- Crash regression: R² was 0.27 (linear) and 0.41 (nonlinear, Crashes = 0.119 ×
  Conflicts^1.419) on conflicts, against 0.68 on volumes (pp.147–148).
- Table 81 (p.143): average hourly conflicts were 0.1 crossing, 53.1 rear-end and 3.1
  lane-change. Crashes split 19.9% crossing, 67.5% rear-end and 12.5% lane-change.
- "There were an inadequate number of crossing conflicts recorded to perform the ranking
  comparison". "While PET seems to be an important surrogate safety measure, it is evident (in
  hindsight) that this measure may be inappropriate for screening out conflict events"
  (p.143).
- VISSIM needed "an additional 16 rules to compensate for inappropriate behavior during
  yellow and red clearance intervals" (p.137).

**Conclusions** (p.271)
- "the traditional (volume-based) crash prediction models were better correlated with the
  crash data than the surrogate measures in all test cases".
- "a good correlation between intersections with abnormally high conflicts and abnormally high
  crashes was not found".
