---
name: Stagoff-Belfort, Ben-Menachem & Beck 2025 — speed cameras and collisions in New York City
description: "Staggered difference-in-differences (Callaway–Sant'Anna, not-yet-treated controls) of 1,868 automated speed cameras in New York City school speed zones, 2014–2023, on police-reported collisions and injuries within buffer zones around each camera; main text read in full; SI appendix (20 pp., Tables S1–S15) read for outcomes, robustness, placebo and violations."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://doi.org/10.1073/pnas.2520328122
    description: DOI; title, authors, volume, issue, article number and date confirmed with Crossref
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12718322/fullTextXML
    description: Europe PMC full-text XML (PMC12718322), as read; CC BY-NC-ND 4.0
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12718322/supplementaryFiles
    description: Europe PMC supplementary files (zip); pnas.2520328122.sapp.pdf, 20 pp., as read
---

Aaron Stagoff-Belfort, Jonathan Ben-Menachem and Brenden Beck. "Can speed cameras make streets
safer? Quasi-experimental evidence from New York City." *Proceedings of the National Academy of
Sciences* 122(50), e2520328122 (2025). The XML has no page numbers; places are given by section.

**The program (Results, "New York City's Automated Speed Enforcement Program")**
- "By law, the city can only install fixed cameras within designated school speed zones: defined
  as streets abutting a school or within a quarter-mile of school property. The city must also
  post notices indicating a camera is in use."
- About 2,300 school speed zones by 2023; "approximately two-thirds of New York City's streets
  were eligible for speed camera placement—including 87% of streets in Manhattan, 82% in
  Brooklyn, and 74% in the Bronx".
- "Speed limit signs are posted ahead of all camera sites." Sites are chosen by NYC DOT "based on
  an analysis of vehicle speeds, road design, and crash history".
- A violation is issued "when a radar unit detects that a driver is traveling more than 10 mph
  above the posted speed limit". The fine is "a flat $50 fine with no points or administrative
  fees, regardless of how far above the speed limit a driver travels". It goes to the registered
  owner, not the driver.
- Pilot authorised August 2013 in 20 school zones; first violation January 2014; expanded to
  750 new school zones in March 2019; 1,868 cameras in the sample by end 2023.

**Design (Materials and Methods)**
- Camera locations are not published; the authors inferred them from the intersections cited
  on speed-camera tickets, dropping addresses with fewer than 100 violations (99.3% of
  violations retained).
- "We drew circular buffers with 900-foot diameters around each camera", clipped along Voronoi
  boundaries where buffers overlap; 600-foot buffers as a robustness check (SI Table S6).
- Unit: buffer-month; outcome log(1 + count) of police-reported collisions or injuries. 234,495
  buffer-months, January 2012 – September 2023; 783,874 collisions, 239,219 injuries,
  18,633,432 violations.
- Estimator: Callaway and Sant'Anna doubly robust, not-yet-treated controls, 40 monthly
  cohorts of 10–90 buffers; event window e ∈ [−12, 6]; pooled ATT over e = 0 to 6; SEs
  clustered by buffer.

**Results ("Camera Enforcement and Traffic Safety Outcomes")**
- Collisions "reduced ... by an average of 5% per month during the first seven months after
  installation (95% CI: −6.8 to −3.2%), amounting to a 30% cumulative reduction".
- Injuries "declined by an average of 2.5% per month over the same period (95% CI: −4.3 to
  −0.6%), yielding a 16% cumulative reduction".
- "the largest effects were observed between three and six months posttreatment"; "effects
  stabilize between months 6 and 10".
- Event-study pre-period ATTs "hover near zero" (Fig. 3).
- Heterogeneity: largest in Brooklyn and Manhattan, smallest in Staten Island and the Bronx;
  larger with more violations and with higher pre-treatment traffic volume (SI Tables S9–S12).
- Violations: "a 26.5% drop from the first to second month and a 47.7% drop from baseline by
  the fifth month" (SI Table S13).
- Spillover: non-causal spatial-weights models suggest "generalized caution rather than
  displaced speeding".

**SI appendix (pnas.2520328122.sapp.pdf; printed page "N of 20" = PDF page)**
- Outcomes: every table reports "Collisions" and "Injuries" only. Table S2 (p. 6), injuries:
  "Pooled ATT -0.025 0.010 [-0.044, -0.006]", "Pooled Percent Reduction -2.47% [-4.33%,
  -0.58%]"; the cumulative row assumes "compounding monthly effects" (table note). The word
  "pedestrian" occurs only in a reference title; no outcome is split by road-user role.
- With covariates (Table S3, p. 7): collisions -0.043 [-0.062, -0.023]; injuries -0.032
  [-0.053, -0.011]. Covariate balance (Table S4, p. 8) lists outcomes only as "Total
  Collisions" and "Total Injuries".
- Placebo, treatment set 12 months early (Table S8): "The logged ATT for collisions is -0.014
  (95% CI: -0.04, 0.012), and for injuries it is 0.025 (95% CI: -0.003, 0.053)."
- Violations (Table S13, p. 17), column "Percent Change from Month 1": month 2, 493.7 mean
  violations, 1,863 cameras, -26.5%; month 5, 351.7, 1,838, -47.7%; month 10, 343.9, 1,826,
  -48.8%; month 20, 281.3, 1,645, -58.1%. Month 1 itself is not tabulated.
- Cohorts (Table S15, p. 19): treated and control units by activation month.

**Limitations stated (Discussion)**
- One city; police-reported collisions only; school-zone sites may differ from other roads;
  plate evasion ("$108 million in lost revenue" in the prior year per a 2024 Comptroller audit).

**Defects and reading notes**
- The 30% and 16% "cumulative" figures are 1 − (1 + δ)^7 with δ = −0.05 and −0.025
  (footnote). The pooled ATT averages the treated-minus-counterfactual difference in each
  post-treatment month; it is not a month-on-month rate of change. Compounding it over seven
  months does not follow from the estimator. Read literally, the estimate is about 5% fewer
  collisions and 2.5% fewer injuries in an average month of the first seven. (Reader's
  inference; the event-study values in Fig. 3 were not read as numbers.)
- The collision data are dated "January 2012 and December 2024" in Data and "January 1, 2012,
  to September 1, 2023" in Collision Data.
- Significance and abstract say "2,000 cameras"; the sample is 1,868.
- The Results section calls the buffers "900-foot circular buffer zones"; Methods says 900-foot
  diameters, i.e. 450-foot radius.
- No result is given separately for pedestrian or cyclist injuries in the main text, although
  the collision records carry role.
- The outcome is log(1 + count), so the percentages are approximate where monthly counts are
  small.
- The main text's "baseline" for violations is month 1 after activation (SI Table S13), not a
  pre-camera level; no pre-activation speeding is measured.
- The camera count in Table S13 falls from 1,863 at month 2 to 1,645 at month 20, so the later
  percentages mix a change in drivers with a change in which cameras are counted.
- The SI has 15 tables; cohorts are Table S15. Neither text reports pedestrian, cyclist or
  motorist outcomes separately.
