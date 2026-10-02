---
name: "Rasouli & Kotseruba (2022) — Intend-Wait-Cross: towards modeling realistic pedestrian crossing behavior"
description: "An agent-based pedestrian crossing model run inside the SUMO traffic simulator: pedestrians with a type, trait, law obedience, gap acceptance, crossing pattern and perceptual noise choose between signalised crosswalks and mid-block crossing, wait for a gap whose threshold falls the longer they wait, and judge gaps with a time-to-collision that allows for vehicle acceleration, vehicle length and noisy perception; evaluated only in simulation. Read in full as the arXiv preprint."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: identifier
    value: doi:10.1109/iv51971.2022.9827410
    description: published version, IEEE Intelligent Vehicles Symposium 2022 (not read)
  - kind: url
    value: https://arxiv.org/abs/2203.07324v1
    description: arXiv preprint v1, 14 March 2022, as read
---

A. Rasouli and I. Kotseruba, "Intend-Wait-Cross: Towards Modeling Realistic Pedestrian Crossing
Behavior." *2022 IEEE Intelligent Vehicles Symposium (IV)*, pp. 83–90. Authors, title,
proceedings and pages are from Crossref. The copy read is arXiv v1; the published version was
not compared with it.

## What was read

The whole preprint, Tables I–II. Figures 7 and 8 were read through their captions and the text;
their plotted values were not extracted.

- **What it is.** "a microscopic agent-based pedestrian behavior model" whose rules represent
  "behaviors of pedestrians as a series of decisions that depend on their individual
  characteristics ... and environmental conditions" (Abstract). It covers tactical decisions;
  strategic and operational levels are left to the simulator (§III).
- **Pedestrian attributes (§IV).** Type (adult, child, elderly); trait (aggressive,
  conservative, average); law obedience ("Law-obedient pedestrians always cross at designated
  crosswalks and obey traffic signals, whereas law-violating ones always jaywalk"; an average
  pedestrian is obedient if the nearest crosswalk is closer than a threshold); gap acceptance
  sampled from a skewed distribution; crossing pattern, "one-stage, when the pedestrian waits
  until all lanes are clear to cross, and rolling gap if the pedestrian begins to cross as soon
  as the gap at the nearest lane becomes available"; and perceptual noise.
- **Waiting lowers the threshold (§V-B.2).** The accepted gap is max(gap_min, f_wt(ped_gap,
  ped_wt)); "the initial gap acceptance of pedestrian is reduced linearly by a constant value
  wtconst for each second while the pedestrian is waiting". If it falls below gap_min,
  "Law-violating pedestrians will increase their crossing speed ... (mimicking running across
  the street)", while average pedestrians "switch their status to law-obedient, find the
  nearest designated crosswalk" (§V-B.4).
- **Time to collision (§V-B.3).** Vehicles are filtered by position and by turn signal. TTC
  allows for acceleration up to min(speed limit, vehicle top speed), and is then adjusted for
  the pedestrian's travel time to each lane and for the time the vehicle's rear takes to pass;
  "Otherwise, pedestrian will collide with the side of the vehicle". The authors "assume the
  vehicles do not exceed the speed limit".
- **Perceptual noise (§V-B.6).** Following Caird and Hancock (1994, not read): perceived TTC
  mean = 0.7 + 0.56 × TTC and standard deviation = 0.17 × TTC + 0.49, with each pedestrian's
  error drawn from N(0, 1); noise is cut to zero below 0.3 s (Table I).
- **Defaults (Table I).** Walking speed means adult 1.51, child 1.48, elderly 1.25 m/s, sd 0.14,
  "set based on the field study by Knoblauch et al." (not read); gap range [3, 8] s; minimum
  gap 2 s; wait-time constant 1 s; distance threshold to crosswalks [30, 60] m; speed-up factor
  3; road speed limit 13.89 m/s; two 3.5 m lanes each way, 3 m sidewalks (§VI-A). Vehicle and
  pedestrian type shares were taken from the PIE driving dataset; "the remaining parameters
  were set empirically to achieve a balanced set of crossing behaviors" (§VI-B).
- **Result against data.** Average-obedience pedestrians jaywalked in "4 − 6% illegal crossings
  obtained in simulation matches the statistics in PIE dataset" (§VI-C). This is the only
  comparison with observed behaviour.
- **TTC methods (Table II; light, medium, heavy = 1 vehicle per 6, 4, 2 s; violating
  pedestrians, one-stage crossing; 5 runs of 1000 steps).** Collisions per run: constant TTC
  3.2 / 5.2 / 5.0; dynamic 3.8 / 5.8 / 5.2; dynamic with adjustment 0.0 / 0.4 / 0.2. Wait time
  rose from 2.7 / 2.2 / 2.3 s (constant) to 3.8 / 3.6 / 4.3 s (dynamic with adjustment).
  Minimum TTC at crossing fell with heavier traffic under every method, e.g. 7.4 → 6.6 → 5.8 s
  for dynamic with adjustment.
- **Crossing pattern (§VI-E, Figure 8).** "wait times for rolling gap strategy are
  significantly shorter than those for one-stage crossing" and stay about the same across
  traffic levels, while one-stage waits rise steeply; one-stage crossings take longer in light
  and medium traffic because pedestrians "may be stuck in the middle of the road".

## Defects and cautions

- **Validation is thin.** The abstract says experiments "validate various aspects of the
  model", but apart from the 4–6% jaywalking share every experiment compares the model with
  itself. Trait, law obedience and the crosswalk threshold were tuned "to achieve a balanced
  set of crossing behaviors", not fitted to data.
- **Shares that do not sum.** Table I gives traits as "Con(40), Agg(40),Avg(2)", 82%, and
  vehicle types as P 30, Bu 20, Bi 30, T 11, M 1, 92%. The first is probably a dropped digit
  (20); the second is not explained.
- **Text against table.** §VI-D says that with perceptual noise "the number of accidents remains
  unchanged"; Table II shows light-traffic collisions rising from 0.0 to 0.4 per run.
- **"Significantly".** Wait-time and duration differences in §VI-E are called significant
  without a test being reported.
- **Collisions are partly an artefact.** The authors say the remaining collisions are "mainly
  due to limitations of the vehicle reactive behavior model", since vehicles see pedestrians
  only "when their paths are aligned". So the collision counts measure the simulator's drivers
  as much as the pedestrian model.
- **Notation.** The skew-normal speed formula in §III-4 is garbled in the preprint text.
