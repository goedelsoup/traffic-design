---
name: "Daganzo 1993 — The Cell Transmission Model, Part I: a simple dynamic representation of highway traffic"
description: "California PATH report UCB-ITS-PRR-93-7, the working form of Daganzo's 1994 Transportation Research B paper. Defines the cell transmission model, a finite-difference form of the LWR kinematic wave model with a trapezoidal flow–density relation q = min{vk, q_max, w(k_j − k)}, for one highway with one entrance and one exit; shows its equivalence to the hydrodynamic model, how it forms and spreads shocks, a variant that keeps shocks sharp, and a look-ahead switch that makes stop-and-go waves. No field data and no parameter values in real units. Read in full from the eScholarship scan."
type: report
obtained: true
retrieved: 2026-11-10
location:
  - kind: url
    value: https://escholarship.org/uc/item/0b6612tk
    description: "eScholarship item, a mechanical scan of the July 1993 PATH report, 58 pages as read (sha256 638b8a18a1e4f2bc…)"
  - kind: identifier
    value: doi:10.1016/0191-2615(94)90002-7
    description: "the journal version, Transportation Research Part B 28(4) 269–287 (1994), not read"
---

C. F. Daganzo, "The Cell Transmission Model. Part I: A Simple Dynamic Representation of
Highway Traffic." California PATH Research Report UCB-ITS-PRR-93-7, Institute of
Transportation Studies, University of California, Berkeley, July 1993. The eScholarship record
dates it 1992; the title page says July 1993. Page numbers below are the report's own. The
journal version, "The cell transmission model: A dynamic representation of highway traffic
consistent with the hydrodynamic theory", TR-B 28(4) 269–287, is from Crossref (resolved
2026-11-10) and was not read.

## What was read

The whole report. The scan carries the notice "This paper has been mechanically scanned. Some
errors may have been inadvertently introduced". Equations were checked against the sense of
the text where the OCR garbled them.

- **Cells and the clock** (pp. 4–5). The road is cut into cells "set equal to the distances
  traveled in light traffic by a typical vehicle in one clock tick". Each cell i has N_i(t),
  "the maximum number of vehicles that can be present", the cell's length times its jam
  density, and Q_i(t), "the maximum number of vehicles that can flow into cell i" in one
  tick. Both may vary in time "to be able to model transient traffic incidents".
- **The recursion** (p. 5, Eqs. 1a–1b). n_i(t+1) = n_i(t) + y_i(t) − y_{i+1}(t), with
  y_i(t) = min{n_{i−1}(t), Q_i(t), N_i(t) − n_i(t)}. The light-traffic rule, all of a cell
  advancing each tick, is assumed to hold "for all flows, unless traffic is slowed down by
  queueing from a downstream bottleneck", on the grounds that "the space-mean speed of freeway
  traffic remains relatively constant, independent of flow, unless flow is close to capacity"
  (p. 4).
- **Boundaries** (p. 6). An output cell of infinite size. Input by a source cell with infinitely
  many vehicles feeding a "gate" cell, whose capacity is the desired input flow and which holds
  "(as a parking lot would) any flow that is unable to enter the link". The result "is
  independent of the order in which the cells are considered at each step".
- **Equivalence to LWR** (pp. 7–9, Eq. 2). The basic recursion approximates the LWR model with
  q = min{vk, q_max, v(k_j − k)}, an isosceles trapezoid, so backward waves move at the
  free-flow speed. A flow set by the sending cell alone "would predict that vehicles queued at a
  traffic light would not advance even after the light turned green" (p. 9).
- **Shocks** (pp. 10–17). Shocks span "1 or 2 cells" and move at the speed vehicle conservation
  gives (Eq. 4). Their width shrinks with the tick.
- **General case** (pp. 19–20, Eqs. 5–6). Backward waves at w ≤ v: q = min{vk, q_max,
  w(k_j − k)}, with q_max ≤ k_j/(1/v + 1/w), and y_i(t) = min{n_{i−1}(t), Q_i(t),
  (w/v)[N_i(t) − n_i(t)]}. Matching w to v "is somewhat unrealistic because in reality waves
  move several times more slowly than free flowing traffic". The discrepancy "can be shown not
  to change the time when approaching vehicles would pass a bottleneck and, hence, not to
  influence the resulting vehicle delay" (p. 19).
- **Illustrative values** (p. 22). For illustration, v = 1, k_A = 50 and "w = 0.25 (a reasonable
  Value)", so q_max = 50 and k_j = 250, in units chosen so that v·dt = 1. No value is given in
  km/h, veh/h or veh/km anywhere in the report.
- **Spreading** (pp. 21–24). With w < v and a finite tick, both shocks and acceleration waves
  spread over a growing number of cells. The author calls the errors minor: they grow at a
  decreasing rate, travel at the right speed, and leave counts on either side uncorrupted.
- **Sharp shocks** (pp. 24–25, Eq. 8). y_i = min{n_{i−1}, Q_i, α[N_i − n_i]}, with α = 1 if
  n_{i−1} ≤ Q_i and α = w/v otherwise. This keeps shocks sharp where light traffic meets a
  denser state downstream. Acceleration waves still spread.
- **Instability** (pp. 26–33, Eq. 9). A two-mode rule, in which drivers follow a more
  aggressive q–k curve when the cell ahead is denser, made a single exit disturbance grow as it
  travelled back. "Although much experimental evidence would be needed to make a strong claim
  for realism, the results described below at least seem to be qualitatively consistent with
  real-life behavior" (p. 28). The model predicts that oscillations "should not increase delay
  unless they result in car stalls or other incidents" (abstract).
- **Measures and large ticks** (pp. 33–36). Read for scope. The model is posed for "simple
  traffic engineering analyses" and as "a fundamental building block for traffic prediction
  over networks".

## Defects noticed

- The scan's OCR garbles symbols and subscripts throughout, e.g. "Yi(t) 5 ni-l(t)" for
  y_i(t) ≤ n_{i−1}(t). Equations were read from the text's sense and the figures, not from a
  clean print.
- The report is for a freeway: one entrance, one exit, no junction and no signal. Its
  justification of the light-traffic rule rests on freeway speeds being near constant below
  capacity, which the report states and does not show for city streets.
- No field data are compared. Agreement is with the hydrodynamic theory's own solutions,
  solved by hand.
