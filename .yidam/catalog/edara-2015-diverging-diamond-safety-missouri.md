---
name: "Edara et al. 2015 — Safety evaluation of diverging diamond interchanges in Missouri (cmr 15-006)"
description: "University of Missouri report for MoDOT: before-after crash evaluation of six diverging diamond interchanges that replaced conventional diamonds, by naive, empirical Bayes and yoked comparison-group methods at interchange and ramp-terminal level, with collision diagrams of fatal and injury crashes. Read in full from MOspace."
type: report
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://hdl.handle.net/10355/100152
    description: MOspace record; full report PDF (49 pp.) and two-page research summary, as read
---

P. Edara, C. Sun, B. R. Claros and H. Brown, *Safety Evaluation of Diverging Diamond
Interchanges in Missouri*. Final Report cmr 15-006, Project TR201406, University of
Missouri-Columbia for the Missouri Department of Transportation and the Mid-America
Transportation Center, January 2015. Details from the title page and the technical report
documentation page; no DOI found.

## What was read

The whole report, Chapters 1–4 with Tables 2.1–3.8; the collision diagrams of Figure 3.1
are partly illegible in the text layer.

- **The design (Chapter 1).** "vehicles drive on the ‘wrong’ side on the crossroad between
  the two crossovers." "The DDI has 18 conflict points (2 crossing, 8 merging, and 8
  diverging), while the conventional diamond interchange has 30 conflict points (10 crossing,
  10 merging, and 10 diverging)", citing others.
- **Sites (§2.1; Table 2.1).** Six DDIs, all replacing conventional diamonds, opened 2009–2012;
  "The after period ranged from one year to four years for the six sites." Crossroad AADT
  (2013, "for reference purpose only") 16,087 to 29,275; ramp terminal spacing 370 to 740 ft; pedestrians carried in the median at
  four sites and at the roadside at two. Crash footprint per the HSM, including "250 ft. (76
  m) from the ramp terminals". Crash reports "had to be manually reviewed in order to correct
  the crash landing problem."
- **Comparison sites (§2.1.2, §3.3.4; Table 3.4).** One "yoked" comparison interchange per DDI;
  sample odds ratios 0.97, 1.01 and 1.00 for FI, PDO and total crashes, all intervals
  including 1.0.
- **Crash types (§3.2; Chapter 4).** 178 months before and 178 after of ramp-terminal fatal
  and injury crashes. "34.3% of ramp terminal-related fatal and injury crashes occurred due
  to collisions between the crossing left turn from inside the crossroad and the oncoming
  through traffic. Due to the crossover design, the DDI completely eliminated this crash
  type". After conversion the top types were rear ends on the exit-ramp right turn and on the
  outside crossroad approach. "sideswipes at the different merging and diverging locations,
  and the loss of control in the bays while making turning movements, increased with the DDI;
  however, none of these types of crashes resulted in any severe injuries." "The wrong way
  crashes inside the crossroad between the two ramp terminals accounted for 4.8% of the
  crashes occurring at the DDI ramp terminals."
- **Severity (§3.3.1).** "There were no fatal crashes at any of the six sites before the
  installation of DDI. There was one pedestrian fatality that occurred during the after
  period at one site". Annual rates across all six: "57.7% for FI (16.8 to 7.1), 26.5% for
  PDO (47.1 to 34.6), and 34.7% for TOT (63.9 to 41.7)."
- **Project level (Tables 3.2, 3.3, 3.5).** Reductions, standard error in brackets: FI 63.2
  (4.1) naive, 62.6 (4.1) EB, 60.6 (4.6) CG; PDO 33.9, 35.1, 49.0; total 41.7, 40.8, 52.9.
  Naive totals: 610 observed after against 1,046.12 expected. EB at project level used no
  local calibration (see defects). Site 6, with 10 months
  after, showed no significant change, and under CG an increase of 163.8% in total crashes.
- **Ramp terminals (Tables 3.6–3.8).** FI 64.3 naive, 67.8 EB, 67.7 CG; PDO 35.6, 53.4,
  47.0; total 43.2, 56.6, 53.3. The west terminal of site 6 had EB −100.5% for PDO, not
  significant.

## Defects noticed

- **The wrong-way share has two denominators.** §3.2 gives 4.8% "of the crashes occurring
  at the DDI ramp terminals"; Chapter 4 gives 4.8% "of all fatal and injury crashes occurring
  at the ramp terminal". The collision diagram covers FI crashes only, so the second is
  presumably meant.
- **Short and uneven after periods.** 10 to 51 months (Table 3.1). The site with the
  shortest, site 6, is the one where the effect vanishes or reverses (Table 3.5).
- **Uncalibrated predictions at project level.** "for the project-level analysis, a calibration
  factor of 1.0 was used for all interchange facilities" (§2.4.2); only the site-specific
  ramp-terminal analysis was calibrated. So the project-level expected counts rest on
  uncalibrated national functions.
- **One yoked comparison per site.** A single matched interchange per DDI; for site 6 the
  comparison's own FI crashes fell from 12 to 2 a year, which drives the −195.7% CG figure
  (§3.3.4).
- **Naive called an upper bound "due to its statistical accuracy"** (§3.3.2). The naive
  method ignores regression to the mean; it bounds nothing for that reason.
- **Adjacent changes not separated.** At site 1 the conversion came with a relocated signal
  and new turn lanes, as the earlier single-site report says
  ([Chilukuri et al. 2011](chilukuri-2011-diverging-diamond-springfield-evaluation.md)).
  The 2015 report does not discuss concurrent works.
- **Pedestrian outcomes not analysed** beyond one fatal hit-and-run in the after period.
- **One state, one designer's practice.** All six DDIs are in Missouri.
