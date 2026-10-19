---
name: "Treiber & Kesting — Traffic Flow Dynamics errata, and the IDM page of traffic-simulation.de"
description: "The authors' errata to their textbook, correcting the city-traffic IDM acceleration in Table 11.2 from 1.0 to 1.5 m/s², and their simulator's IDM page on what to change for city traffic; both read in full."
type: report
obtained: true
retrieved: 2026-10-18
location:
  - kind: url
    value: https://traffic-flow-dynamics.org/res/ErrataTrafficFlowDynamics.pdf
    description: errata to Traffic Flow Dynamics (Springer, 2013), read in full
  - kind: url
    value: https://traffic-simulation.de/info/info_IDM.html
    description: the simulator's IDM explanation page, read in full
---

M. Treiber and A. Kesting, errata to *Traffic Flow Dynamics: Data, Models and Simulation*,
Springer 2013; and the IDM page of traffic-simulation.de.

## What was read

- **Table 11.2, city traffic.** The textbook's typical IDM values for cars in city traffic are
  v0 54 km/h, T 1.0 s, s0 2 m, a 1.0 m/s² and b 2.0 m/s², with δ 4. The errata correct one:
  "Table 11.2, page 190: Typical acceleration in city traffic are 1.5 m/s2 , not 1.0 m/s2 ."
- **The simulator page.** "For city traffic, one would adapt the desired speed while the other
  parameters essentially can be left unchanged."

## Defects noticed

- **Typical, not fitted.** Table 11.2 gives values the authors judge typical. Neither document
  says what data they rest on.
- **The two disagree.** The page says only v0 changes for the city, while the table's T, a and
  b for the city differ from its motorway column.
