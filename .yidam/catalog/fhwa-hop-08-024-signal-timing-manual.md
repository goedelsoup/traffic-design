---
name: "Koonce et al. 2008 — Traffic Signal Timing Manual (FHWA-HOP-08-024)"
description: "FHWA's 2008 practitioner manual on signal timing; read for its cycle-length section, which gives Webster's optimum cycle formula and the HCM estimate, and for its notes that long cycles raise pedestrian delay and may lower pedestrian compliance."
type: report
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://ops.fhwa.dot.gov/publications/fhwahop08024/fhwa_hop_08_024.pdf
    description: the full PDF as downloaded from FHWA Operations
---

P. Koonce (principal investigator), L. Rodegerdts, K. Lee, S. Quayle, S. Beaird, C. Braud,
J. Bonneson, P. Tarnoff and T. Urbanik. *Traffic Signal Timing Manual*. FHWA-HOP-08-024.
Federal Highway Administration, Washington, DC, June 2008. Prepared by Kittelson &
Associates, Inc. Bibliographic details are from the technical report documentation page.

**What was read:**
- **Table 2-1** (p.2-4), signal timing strategies: for a "Pedestrian/Bicycle-Focused"
  policy in "Downtowns, Schools, Universities, Dense Multi-Use Development, Parks", the
  first strategy listed is "Shorter cycle lengths to reduce wait times".
- **§2, p.2-6**: an operations standard keyed to vehicle level of service "may result in long
  pedestrian crossing times, yellows, and all-reds, which can increase the cycle length".
  "The long cycle lengths increase the delay for pedestrians, which may reduce the compliance
  of pedestrians or increase mid-block crossings (to avoid the signal)."
- **Walk interval** (pp.5-14 to 5-15): "The MUTCD ( 19 ) indicates that the minimum walk
  duration should be at least 7 seconds, but indicates that a duration as low as 4 seconds may
  be used if pedestrian volumes are low". Table 5-8 gives 10 to 15 s for high pedestrian
  volume areas, 7 to 10 s for typical volume and a longer cycle, 7 s for typical volume and a
  shorter cycle, and 4 s for negligible volume.
- **Cycle length, critical intersection methods** (pp.6-32 to 6-35).
  - "Webster used computer simulation and field observation to develop a cycle-optimization
    equation intended to minimize delays when arrivals are random."
  - Equation 6-1 (p.6-32): C = (1.5 L + 5) / (1.0 − Y), where C is the "optimum cycle
    length, (s)", Y the "critical lane volume divided by the saturation flow, summed over the
    phases" and L the "lost time per cycle, (s)".
  - Figure 6-19 (p.6-33) plots C against Y from 0.65 to 0.95 for lost times of 8, 12 and 16
    seconds, on an axis that stops at 180 s.
  - Equation 6-2 (p.6-33), the HCM quick estimate, C = L / (1 − min(CS, RS)/RS), with "RS =
    reference sum flow rate = 1,710 · PHF · fa (veh/h)". The HCM maximum is set locally,
    "such as 150 seconds"; "The minimum cycle length suggested for use is 60 seconds."
    (pp.6-33 to 6-34)
  - pp.6-34 to 6-35: "Y is the sum of the critical lane flows divided by 1900". "If Y = 1, the
    intersection is saturated and the equation is no longer applicable." "Shorter cycle
    lengths reduce delay, provided they do not result in inadequate intersection capacity."
    "Oversaturated conditions require special considerations, and these models are not valid
    during that range of conditions."
  - p.6-34 lists cases where long cycles add congestion: spillback downstream, turn-bay
    overflow, and variable actuated greens.
- The approach "considers a signalized intersection in isolation" and is "based on the
  assumption that vehicular delay is most important" (p.6-32).

Webster's own report (Road Research Technical Paper No. 30, HMSO, 1958; reference 14) was not
obtained. The formula is taken from this manual.

**Defects noticed:**
- Equation 6-2 does not address "pedestrian crossing requirements" (p.6-33), and Equation
  6-1 is described as resting on vehicular delay. Neither gives pedestrian delay.
- The manual gives no source or data for the claim that long cycles reduce pedestrian
  compliance; it is stated as "may".
- "1900" on p.6-34 is given without units; the HCM convention of vehicles per hour of green
  per lane is not stated.
