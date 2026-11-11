---
name: "TCRP Report 100 (2003) — Transit Capacity and Quality of Service Manual, 2nd edition, Part 3: Quality of Service"
description: "The TCQSM's restatement of the HCM 2000 pedestrian crossing procedure: the critical gap tcg = Lx/Sp + tps, the unsignalized crossing delay, the signalized crossing delay, the 30 s impatience threshold and the walking speeds 1.2 and 1.0 m/s; pp. 3-10, 3-38 to 3-41 read."
type: report
obtained: true
retrieved: 2026-11-11
location:
  - kind: url
    value: https://onlinepubs.trb.org/onlinepubs/tcrp/docs/tcrp100/Part3.pdf
    description: "Part 3 of the TRB PDF, as read; sha256 39fe06a7ab61e6dddc7db70150c75c1d6be5ffc3da099fca8d4ec624062d9490"
---

Kittelson & Associates, KFH Group, Parsons Brinckerhoff Quade & Douglass and K. Hunter-Zaworski.
*Transit Capacity and Quality of Service Manual*, 2nd edition. TCRP Report 100. Transportation
Research Board, Washington, DC, 2003. Part 3, *Quality of Service*. The manual cites the
pedestrian procedures to its reference R16, the *Highway Capacity Manual 2000*. The HCM itself
was not read.

## What was read

- **p. 3-10, impatience.** "Pedestrians start exhibiting risk-taking behavior (e.g., jaywalking
  or running across the street) when their delay exceeds 30 seconds.(R16)"
- **p. 3-38, Population Factor.** "Pedestrian walking speed is highly dependent on the
  proportion of elderly pedestrians (65 years or older) in the walking population.(R16) The
  average walking speed of a younger adult is 4.0 ft/s (1.2 m/s), but when elderly pedestrians
  constitute 20% or more of the pedestrian population, a 3.3 ft/s (1.0 m/s) average speed should
  be used."
- **pp. 3-39 and 3-40, signalized crossings, Equation 3-4.** dp = 0.5(C − g)²/C, where dp is
  the average pedestrian delay (s), C the cycle length (s) and g the "effective green time for
  pedestrians (WALK time + 4 s of flashing DON'T WALK)". Exhibit 3-23 computes it for cycle
  lengths of 60 to 180 s, with the WALK time "the greater of 7 s or 5% of the cycle length",
  giving delays of 20 to 78 s.
- **p. 3-40, unsignalized crossings.** This is "where pedestrians do not have the right-of-way
  (or where motorists do not grant pedestrians their legal right-of-way)". "Determining delay is
  a two-step process. First, the pedestrians' critical gap is determined, which is the shortest
  gap in traffic (in seconds) that pedestrians can safely use to cross the street."
  - **Equation 3-5.** tcg = Lx/Sp + tps. Here tcg is the pedestrian critical gap (s), Sp the
    "average pedestrian walking speed (ft/s, m/s)", Lx the crossing distance (ft, m) and tps the
    "pedestrian start-up and end clearance time (s)".
  - **Walking speed.** "Where elderly pedestrians make up 20% or less of the pedestrian
    population, a 4.0 ft/s (1.2 m/s) walking speed can be used; where elderly pedestrians are
    more numerous, a 3.3 ft/s (1.0 m/s) speed should be used. A default value of 3 seconds for
    pedestrian start-up and end clearance time may be used.(R16)"
  - **Margin note.** "The 4.0-second default is not representative of all pedestrians. Field
    observations of pedestrian speeds may be appropriate in some circumstances."
  - **Equation 3-6.** dp = (1/v)(e^(v·tcg) − v·tcg − 1), where v is the "vehicular flow rate
    (veh/s)".
  - **Refuges.** "In situations where a pedestrian refuge is provided in the middle of the
    street, and pedestrians tend to use that refuge to cross the street in two stages, delay
    should be determined individually for each direction of the street crossed, and then summed
    to determine the total delay."
- **p. 3-41.** "Where pedestrians have the right-of-way at an unsignalized crossing, they will
  experience a minimal amount of delay waiting to make sure that traffic will stop for them
  before they start to cross the street. This delay is well below the 30-second pedestrian
  impatience threshold".
- **p. 3-41, Exhibit 3-24.** Average delay (s) at unsignalized crossings with no pedestrian
  right-of-way, by flow (200 to 2,000 veh/h) and crossing distance (15 to 72 ft, 1 to 6 lanes).
  It is "Calculated from Equation 3-5 and Equation 3-6, using a pedestrian walking speed of
  4.0 ft/s (1.2 m/s) and a pedestrian start-up and end clearance time of 3 seconds." Examples:
  - at 600 veh/h: 4, 12, 30, 52, 97 and 172 s for 1 to 6 lanes;
  - at 200 veh/h: 1, 3, 6, 8, 13 and 19 s.

  Delays over 5 min 30 s are starred.

## Checks made here

- Exhibit 3-24 at 2 lanes (24 ft) and 600 veh/h: tcg = 24/4 + 3 = 9 s, v = 0.167 veh/s, and
  Eq 3-6 gives 11.9 s, which the exhibit prints as 12.
- Exhibit 3-23 at 1 lane: C = 60 s, g = 7 + 4 = 11 s, and Eq 3-4 gives 20.0 s, as printed.

## Defects

- **Second-hand.** Every equation is the HCM 2000's, restated. The HCM 2000 itself was not read,
  so its equation numbers, and any change in HCM 2010 or later, are not known here.
- **Where the speeds switch.** p. 3-38 switches to 1.0 m/s at "20% or more" elderly, and p. 3-40
  at "more numerous" than 20%. At exactly 20% the two pages disagree.
- **Elderly is not defined as in NCHRP 562.** Here elderly means 65 or older. NCHRP 562's "old"
  means observed as older than 60.
- **The metric figures are rounded.** 4.0 ft/s is 1.22 m/s and 3.3 ft/s is 1.01 m/s. The
  manual prints 1.2 and 1.0.
