---
name: "Zawodny et al. 2023 — Shortening level crossing closure by detecting train speed, with a simulated case near Wrocław"
description: "At a gated level crossing beside a village rail stop in south-western Poland, three measured closures lasted 143–172 s; a Vissim simulation of the three road approaches with closure cut to 54 s, by detecting train speed and deceleration, lowered mean vehicle delay by 64–90% and maximum queue by 55–82%. One site, simulated, with no safety evaluation."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC10384084
    description: Europe PMC full text (PMC10384084), read in full via the fullTextXML endpoint
  - kind: url
    value: https://doi.org/10.3390/s23146619
    description: publisher DOI
---

M. Zawodny, M. Kruszyna, W. K. Szczepanek and M. Korzeń, "A New Form of Train Detection as a
Solution to Improve Level Crossing Closing Time." *Sensors* 23(14) (2023) 6619, published
23 July 2023. Authors, title, journal, volume, issue and date are from Crossref; the article
number is from the full text. Sections, equations and tables are cited, as the full text has
no page numbers.

## What was read

The whole article, tables and figure captions. Figures 1 and 2 were not seen.

- **Background, cited not read.** "In Poland, 44.9% of level crossings have no signals or
  barriers (category D) [31]. However, these level crossings account for 65.7% of crashes";
  in the EU, level crossing deaths are "only 1% of all road-related fatalities" (§1).
- **Method.** Today a train is detected at a fixed point and the crossing closes at once; a
  detection point set for the line's top speed is "inefficient, especially when a stop is
  behind a detection point, which causes the level crossing to close when the train is
  standing next to the platform" (§1). The proposal measures train speed and acceleration by
  radar or LIDAR and closes the crossing only as late as an arrival-time formula allows (§2,
  Eqs. 1–5).
- **Site and measurements.** A crossing at Nadolice Wielkie, in the Wrocław agglomeration,
  with a rail stop 50 m away; measured "on Wednesday from 1:00 p.m. to 4:00 p.m." (§3).
  Peak-hour approach volumes 398, 348 and 244 vehicles (Table 1). Three closures of 172, 163
  and 143 s, with the train arriving 144, 125 and 115 s after the red signal (Table 2).
- **Clearance arithmetic.** Vehicle evacuation time (3.5 m + 2 × 4 m + 12 m) at 30 km/h is
  2.82 s (Eq. 6). For pedestrians at 1.4 m/s it is "8.21 s, rounded up to 9 s"; with 3 s for
  a user who "will not notice or stop in time" and 6 s for the gates, "18 s in total" (§3).
  The reduced closure is given as 20 s passenger exchange + 9 s + 19 s for the train to clear
  + 6 s gate opening = 54 s (§3).
- **Results, simulated** (PTV Vissim 2021, Tables 3–5). Against the 172 s closure, the 54 s
  closure cut maximum queue from 212.7 to 61.4 m (north-west), 113.9 to 42.5 m (south-east)
  and 60.2 to 10.7 m (north-east), and mean delay from 44.2 to 5.4, 12.9 to 2.8 and 20.2 to
  2.0 s/veh. Against the 143 s closure the cuts were 54.9–80.9% (queue) and 63.6–86.8%
  (delay). "The value decreased by 68.6%" for the closure itself (§4).

## Defects noticed

- The Conclusions claim delays fell "by not less than 75%" and queues "by not less than
  60%", but Table 5 gives 63.6% (delay) and 54.9% (queue) for the south-east approach. The
  §4 summary also calls the improvement "at a minimum level of 60%".
- The safe closing time is built up to "18 s in total" and then entered as 9 s in the 54 s
  sum (§3).
- Equations 1 and 2, as rendered in the full text, are dimensionally inconsistent: Eq. 1 adds
  a distance over an acceleration to a time, and Eq. 2 bounds a speed by a distance over a
  speed. Eq. 7's value of 18.97 s is the square root of 2 × 180 m / 1.0 m/s², so a root sign
  may have been lost in rendering.
- The pedestrian length is "calculated as 0 s", a unit slip (§3).
- "traffic intensity is greater by 61.3%" for the north-west approach (§4); 398 against 244 is
  63.1% greater.
- Only vehicles are simulated; pedestrian delay is not reported, though the pedestrian
  clearance sets the closure. Number of simulation runs and random seeds are not stated.
- The 54 s closure is asserted to keep "traffic safety", but no safety measure is computed;
  the paper relies on CCTV obstacle detection that it places out of scope (§2).
- Table column headings read "Relatively Absolution" and "Change Absolution"; "intel" is used
  for approach throughout.
