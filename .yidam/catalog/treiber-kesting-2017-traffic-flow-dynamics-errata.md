---
name: "Treiber & Kesting — Traffic Flow Dynamics errata, and the IDM page of traffic-simulation.de"
description: "The authors' errata to their textbook, correcting the city-traffic IDM acceleration in Table 11.2 from 1.0 to 1.5 m/s² and printing an updated table with columns for cars on freeways, cars in cities, trucks on freeways and pedestrians in single file, and their simulator's IDM page on what to change for city traffic; both read in full."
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
- **The updated table**, re-read 2026-11-10. The same erratum says "the typical parameter
  values of this table are valid for cars, only. On freeways/highways, trucks (and their
  drivers) are characterized by a desired speed of 80 km/h. In any scenario, the time-gap
  parameter of trucks is of the order of 2 s, and the acceleration and comfortable
  deceleration parameters are somewhat lower than that for cars." It then prints the table
  with four columns. Cars, freeway: v0 120 km/h, T 1.0 s, s0 2 m, δ 4, a 1.0 m/s², b 1.5 m/s².
  Cars, city: v0 54 km/h, T 1.0 s, s0 2 m, δ 4, a 1.5 m/s², b 2.0 m/s². Trucks, freeway:
  v0 80 km/h, T 1.8 s, s0 3 m, δ 4, a 0.5 m/s², b 1.0 m/s². Pedestrians, single file:
  v0 5 km/h, T 0.8 s, s0 0.2 m, δ 1, a 1.5 m/s², b 2.0 m/s². No column gives a vehicle length
  or a truck column for city traffic. A further erratum for Figure 11.10 says its city
  scenario ran at a = 1.5 m/s², "more realistic for city traffic".
- **The simulator's own table** gives a car and a truck: v0 120 and 80 km/h, T 1.5 and 1.7 s,
  s0 2.0 m for both, a 0.3 m/s² for both, "Very low values to enhance the formation of
  stop-and go traffic. Realistic values are 0.8 to 2.5 m/s²", and b 3.0 and 2.0 m/s². These
  are the simulator's settings, not the textbook's typical values.

## Defects noticed

- **Typical, not fitted.** Table 11.2 gives values the authors judge typical. Neither document
  says what data they rest on.
- **The two disagree.** The page says only v0 changes for the city, while the table's a and b
  for the city differ from its freeway column. Its T does not: both columns give 1.0 s. This
  entry said until 2026-11-10 that T differed too, read against no table; the updated table
  corrects it.
