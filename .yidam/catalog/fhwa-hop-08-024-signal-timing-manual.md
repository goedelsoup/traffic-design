---
name: "Koonce et al. 2008 — Traffic Signal Timing Manual (FHWA-HOP-08-024)"
description: "FHWA's 2008 practitioner manual on signal timing; read for its cycle-length section, which gives Webster's optimum cycle formula and the HCM estimate, for its lost-time section, which gives a start-up lost time of about 2 s and the HCM's default of 4 s of lost time per phase, and for its notes that long cycles raise pedestrian delay and may lower pedestrian compliance."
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
- **Pedestrian clearance** (pp.5-15 to 5-16, Table 5-9).
  - "When the pedestrian clearance interval begins, pedestrians should either complete their
    crossing if already in the intersection or refrain from entering the intersection until
    the next pedestrian walk interval is displayed."
  - "Note that previous editions of the MUTCD only required the clearance time to be as long
    as needed for the pedestrian to reach the center of the farthest traveled lane."
  - "Pedestrian clearance time is computed as the crossing distance divided by the walking
    speed." "The MUTCD recommends a walking speed value of 4.0 feet per second (ft/s)."
  - Table 5-9, PCT = Dc / vp: at 3.5 ft/s, 11 s for 40 ft, 17 s for 60 ft, 23 s for 80 ft and
    29 s for 100 ft; at 3.0 ft/s, 13 to 33 s; at 4.0 ft/s, 10 to 25 s.
  - Two agency practices: the clearance ends at the onset of yellow (PC = PCT), or part of it
    runs in the change period (PC = PCT − (Y + R)). "The practice of exclusing the change and
    clearance intervals may place pedestrians at risk if a concurrent permissive left turn
    movement is receiving a yellow".
- **Lost time and capacity** (§3.3, pp.3-5 to 3-7), re-read 2026-11-10 from the same PDF
  (sha256 675df7af…).
  - The first vehicles' delay in getting moving "is defined as the start-up lost time or
    start-up delay and is commonly assumed to be approximately 2 seconds. After approximately
    the fourth vehicle in the queue, the flow rate tends to stabilize at the maximum flow rate
    that the conditions will allow".
  - Vehicles passing during the yellow are "yellow extension"; "The unused portion of the
    yellow change interval and red clearance interval is called clearance lost time." No value
    is given for either.
  - "The HCM defines a default value of 4 seconds per phase for total lost time (the sum of
    start-up lost time and clearance lost time)." Equation 3-1: g = G + Y + R − (l1 + l2).
  - Equation 3-2: c = s(g/C). Saturation flow rates "commonly range from 1,500 to 2,000
    passenger cars per hour per lane", against an ideal "typically assumed to be 1,900".
- **Skew** (§3, p.3-2): a 61-foot crosswalk "can extend to 76 feet if the intersection is
  skewed to 60 degrees"; "for a pedestrian walking speed of 3.5 ft/s, the clearance interval
  increases from 18 seconds to 22 seconds."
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
- The 4.0 ft/s walking speed the manual attributes to the MUTCD is the pre-2009 value; the
  2009 and 2023 editions use 3.5 ft/s. Table 5-9 and the equation numbering (PC = PCT is
  labelled 5-3 but called "Equation 5-4") are otherwise consistent with the text.
- Equation 6-2 does not address "pedestrian crossing requirements" (p.6-33), and Equation
  6-1 is described as resting on vehicular delay. Neither gives pedestrian delay.
- The manual gives no source or data for the claim that long cycles reduce pedestrian
  compliance; it is stated as "may".
- "1900" on p.6-34 is given without units; the HCM convention of vehicles per hour of green
  per lane is not stated.
