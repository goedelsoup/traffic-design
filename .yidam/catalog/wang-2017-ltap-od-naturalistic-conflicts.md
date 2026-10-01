---
name: "Wang, Zhao, Peng & LeBlanc (2017) — Analysis of unprotected intersection left-turn conflicts based on naturalistic driving data"
description: "About 6,800 left-turn-across-path, opposite-direction encounters at unprotected US intersections, recorded by the front radar of instrumented light vehicles and heavy trucks in the IVBSS field test (Michigan and Ohio, 2009–2010); compares the straight-driving and turning vehicles' speeds and margins by the straight vehicle's type and by season."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/1702.00135v2
    description: arXiv preprint, version 2 dated 3 April 2017, 6 pages (read in full)
---

X. Wang, D. Zhao, H. Peng and D. J. LeBlanc (2017). Analysis of unprotected intersection
left-turn conflicts based on naturalistic driving data. arXiv:1702.00135 [cs.SY], version 2.
Bibliographic details from the arXiv record and the title page. No journal reference is given
on the arXiv record.

## What was read

The whole text. Figures 8–11 hold the distributions and were not read as images; only what
the text states is recorded here.

- **Data (§II, Table I).** The Integrated Vehicle-Based Safety Systems field test. Light
  vehicles: "16 identical prototype vehicles were driven by 108 drivers for their own personal
  use for over six weeks". Heavy trucks: "18 male commercial truck drivers from Con-way Freight
  drove 10 equipped Class 8 tractors for 10 months". Most truck trips were in "the lower
  peninsula of Michigan (63 %) and Ohio (33 %)".
- **Which events (§III-B).** Encounters are recorded only by the straight-driving vehicle:
  "we use only the scenarios recorded by SdVs". The intersection "has a stop sign or a set of
  signal lights", and protected turns are screened out by speed, not by signal state.
- **Size (§III-B).** "HT has 5,780 eligible LTAP/OD events, whereas LV has 1,055."
- **Measure (§IV-A).** At the moment the turning vehicle crosses the straight vehicle's path,
  the time to the conflict point is the straight vehicle's distance to that point divided by
  its speed.
- **Speeds (§IV-B).** "Most vSdV ranges from 12 to 20 m/s, whereas most vT V is less than 10
  m/s at the conflict point."
- **Truck effect (§IV-B).** Turning drivers facing a truck "tend to turn with less aggressive
  speed", and the turning vehicle "behaves more conservatively when confronted by an HT coming
  from the opposite direction than an LV".
- **Season (§IV-C).** "p-value > 0.6" for all eight summer–winter comparisons, and the
  authors were "not able to distinguish" the summer turns from the winter ones on these
  measures.

## Defects noticed

- **No crashes.** These are ordinary turns in front of an instrumented vehicle, measured as
  margins. Nothing links the margins to crash risk.
- **No test for the truck effect.** The text calls the difference significant but reports no
  test statistic or p-value for it. The distributions are only in figures.
- **Drivers differ by platform.** The trucks were driven by 18 or 20 professional men (text
  and Table I disagree). The light vehicles were driven by 108 members of the public. A truck
  is also larger and may be seen earlier. Vehicle type is not the only difference.
- **Unprotected status inferred.** Protected turns are screened out by speed thresholds, not
  by signal records.
- **Short conference-style paper.** No sensitivity analysis or error estimates for the
  trajectory reconstruction.
