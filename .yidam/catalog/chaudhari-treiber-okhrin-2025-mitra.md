---
name: "Chaudhari, Treiber & Okhrin 2025 — MiTra: drone trajectories on a 900 m freeway section with ramps (Milan)"
description: "Six drones recorded a 900 m section of the A50 urban freeway in Milan with two on-ramps and two off-ramps for 135 minutes on one weekday afternoon, from free flow into stop-and-go congestion; reports lane-change incidence by vehicle type and backward wave speeds read from the trajectories. Read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12241643/fullTextXML
    description: Europe PMC full text (PMC12241643), CC BY 4.0, as read
  - kind: url
    value: https://doi.org/10.1038/s41597-025-05472-0
    description: publisher DOI
---

A. A. Chaudhari, M. Treiber and O. Okhrin, "MiTra: A Drone-Based Trajectory Data for an
All-Traffic-State Inclusive Freeway with Ramps." *Scientific Data* 12 (2025) 1174, published
online 9 July 2025. Authors, title, journal, volume, article number and date are from Crossref.

## What was read

The full text from Europe PMC: Abstract, Background, Methods, Data Records, Technical
Validation and Usage Notes. The trajectory files themselves were not downloaded.

- **Site and recording.** "a 900 m stretch with four ramps (two on-ramps and two off-ramps)
  and six lanes plus additional lanes for ramp connections" on the A50 in Milan (Methods,
  Road Section Selection). Recorded on Thursday 27 April 2023 from 15:15; "nine flights with
  an average duration of 15 min (except the first flight), resulting in 135 min of net
  recorded data over a span of 3.5 h" (Methods). Six DJI Mini 2 drones at 120 m, 4K at
  30 frames per second; regulations kept them "approximately 130 m to the side of the road"
  (Technical Validation).
- **Counts.** "124 641 vehicle trajectories using single drone videos … and 24 161
  trajectories through the stitched footage of all six drones". Vehicle mix: cars 73%,
  medium vehicles 13.4%, heavy vehicles 11.3%, motorcycles 2.1%, buses 0.2%. "76.9% moved
  straight on the highway, while 13% merged and 10.1% diverged" (Descriptive Aspects).
- **Lane changes.** "51.9% of the vehicles within the dataset executed lane changes. Among
  these, 24.8% underwent a single lane change, while 27.1% changed lanes multiple times."
  "52.8% of cars, 49.3% of medium vehicles, and 42.3% of heavy vehicles engaged in lane
  changes, whereas a higher proportion, 85.7%, of motorcycles exhibited this behavior"
  (Descriptive Aspects). No lane-change durations, gaps or lateral speeds are reported.
- **Wave speeds.** "For Flight 4, the space-time plot shows backward-propagating waves, with
  a wave speed of approximately 4.3 m/s. In Flight 8, where the traffic was fully congested
  with stop-and-go waves, the wave speed decreased to around 4 m/s". From the flow-density
  plot of a 100 m window, the wave speed "is estimated to be around 4.6 m/s" (Technical
  Validation, Space-Time Plot Validation).
- **Tracking defects.** In the single-drone data, "26 instances of longitudinal jumps by
  three vehicles and 914 instances of lateral jumps shown by 595 vehicles out of 124 641
  vehicles" (Technical Validation). A lateral offset at the drone 5–6 stitch point
  "occurs consistently across vehicles in the three lanes".

## Defects noticed

- The Abstract says "Nearly half of the vehicles executed lane changes"; the text gives
  51.9%, which is more than half.
- "Among these, 24.8% … 27.1%" reads as shares of the lane-changers, but the two sum to
  51.9%, so both are shares of all vehicles.
- The denominator of the lane-change shares is not stated: whether it is the 24,161
  stitched trajectories or the 124,641 single-drone ones. Nor is it said whether a ramp
  merge or diverge counts as a lane change, or how a lane change was detected.
- The Abstract gives "124 641 vehicle trajectories, averaging 650 m in length after
  stitching", attaching the stitched average to the single-drone count. 24,161 × 650 m is
  about 15,700 km, not the "more than 20 000 km" stated in Descriptive Aspects. (Reader's
  arithmetic.)
- Lateral tracking jumps, and the systematic lateral offset at a stitch point, could each
  register as a lane change; the paper does not say whether they were filtered before the
  lane-change shares were computed.
- The text says the change from 4.3 to 4 m/s illustrates "how wave speed reduces in more
  congested conditions". Two approximate values from two flights do not show a trend.
- One site, one afternoon, one weather condition.
