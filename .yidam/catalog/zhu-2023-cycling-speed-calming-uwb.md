---
name: "Zhu, Yue, Suzuki, Kim, Yu & Lan (2023) — A UWB/INS trajectory tracking system application in a cycling safety study"
description: "On a campus test site in Beijing, about 30 young riders per condition approached a marked pedestrian crossing on a cycle lane at preset speeds; static and LED warning signs did not lower mean speed in the conflict zone, while a kerb extension followed by a small-radius serpentine curve cut it from 4.21 to 3.27 m/s (fast runs) and 3.15 to 2.78 m/s (slow runs) and narrowed the spread."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: identifier
    value: doi:10.3390/s23073629
    description: publisher DOI
  - kind: identifier
    value: pmc:PMC10098515
    description: full text read via Europe PMC fullTextXML, including Tables 1 and 2; CC BY 4.0
---

S. Zhu, H. Yue, T. Suzuki, I. Kim, L. Yu and Q. Lan (2023). A UWB/INS Trajectory Tracking
System Application in a Cycling Safety Study. *Sensors* 23(7), 3629.
doi:10.3390/s23073629. Bibliographic details from Crossref.

## What was read

The full text, Tables 1 and 2. Figure 3, which draws the layouts, was not read as an image.
Most of the paper is about the tracking hardware; the speed-calming test is §3 and §5.

- **Riders (§3.1).** "approximately 30 participants were recruited from the Beijing Jiaotong
  University (BJTU) campus" for each scenario, "64% males and 36% females", aged "from 18 to
  24 years, and all were reported to be frequent cyclists".
- **Site (§3.3).** Riders came off a straight run-up, and "a crosswalk of high-quality level
  asphalt pavement was located 20 m ahead". "Standard road marking is the baseline", against
  "static signs, LED-enhanced active warning signs, and, in particular, a new geometric design
  for the bicycle lane". "Both passive and active signs were attached to a pole at the
  roadside." Tests were "during the daytime with normal daylight and without road water".
- **The geometry.** "The entire geometry consists of a curb extension and a serpentine
  curve. The curb extensions extend the pedestrian sidewalk into the cycling lane at an
  intersection." It starts "with a 5.48 m long curb extension to narrow cycling lane and a
  3 m radius curve of 49 degrees to the intersection". It "was drafted by trial and error in
  the field". The authors warn that "if the radius is excessively small, the road segment can
  cause uncomfortable deceleration, even falling from bicycles".
- **Procedure.** Two preset cruising speeds, "speed lower than 4.2 m/s (15 km/h) and greater
  than 4.2 m/s". Riders were "asked to cruise, brake, or steer comfortably as they usually do
  when riding bicycles in traffic". "Participants were informed about the deployment of
  traffic management measures when this occurred." "Some trials were excluded from the
  analysis due to technical issues or a failure to follow instructions."
- **Mean speed in the conflict zone, m/s, with sample variance (Table 1).**

  | Measure | Fast runs mean | variance | Slow runs mean | variance |
  |---|---:|---:|---:|---:|
  | Road marking (baseline) | 4.21 | 0.6 | 3.15 | 0.25 |
  | Passive warning sign | 4.30 | 0.25 | 3.07 | 0.39 |
  | Active warning sign | 4.36 | 0.81 | 3.03 | 0.5 |
  | Proposed geometric design | 3.27 | 0.14 | 2.78 | 0.12 |

  The p-values in Table 1 test the variances against the baseline. Those in Table 2 test the
  means: for the signs they run from 0.2196 to 0.4301, "Insignificant"; for the geometry they
  are 3.55 × 10⁻¹⁴ (fast) and 8.57 × 10⁻⁶ (slow), "Significant".
- **Conclusions (§5–6).** "the passive warning sign and active warning sign, could not reduce
  the speed significantly in the conflict zone". "the proposed geometry can reduce the
  variance of speeds significantly compared to the base scenario". "Although the radius is
  not large enough to force cyclists to brake, the cyclists have to change behaviors to keep
  cruising and stop pedaling, even braking." The authors add that "the capacity loss and
  installation cost should be taken into consideration" before use.

## Defects noticed

- **A test site, not a street.** Riders knew they were in an experiment, were told when a
  measure was in place, and were set a speed to hold. The signs had no novelty or
  enforcement behind them either way.
- **Young, frequent riders only**, aged 18 to 24.
- **No collisions or conflicts measured.** The outcome is mean speed in the conflict zone.
  The claim that the design "could avoid accidents and reduce the severity" is not tested.
- **Unpaired groups and a confusing Table 2.** The authors treat samples as unpaired
  "due to participant randomness compounded by data cleaning". Table 2's numeric column
  (27 to 101) is labelled both "Comparison" and "Sample Size", so the group sizes are not
  certain.
- **One geometry, found by trial and error.** No other radius or extension length was
  tested, so there is no curve of speed against radius.
- **The bicycle was an 18-speed instrumented urban bicycle**, not the riders' own.
