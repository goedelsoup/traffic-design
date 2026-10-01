---
name: "Hossain et al. 2025 — Behavioral and psychological determinants of pedestrian collisions on arterial roads"
description: "Random-parameter multinomial logit models of injury severity in 3,336 police-reported pedestrian crashes on Louisiana principal and minor arterials, 2017–2021; a midblock-crossing indicator shifts severity toward fatal-or-severe on principal arterials. Severity given a crash, not crash risk."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12394426/fullTextXML
    description: full text XML from Europe PMC, read in full including Tables 2–8; CC BY-NC-ND 4.0
  - kind: url
    value: https://doi.org/10.1038/s41598-025-16762-3
    description: publisher DOI
---

A. Hossain, S. Das, M. Jafari, M. Starewich, R. Chakraborty and B. Kutela, "Behavioral and
psychological determinants of pedestrian collisions on arterial roads with evidence from
random parameter models." *Scientific Reports* 15, 31684, 2025. PMC12394426. Authors, title,
journal, volume, article number and DOI are from Crossref. Licence CC BY-NC-ND 4.0.

## What was read

The whole article from the Europe PMC full-text XML, including Tables 2–8. Figure 3, the
marginal-effect chart, is an image and was not read; Table 8 carries the same values.

- Dataset: "The primary database consists of 7,399 pedestrian crashes (KABCO severity level)
  in Louisiana during the (2017–2021) period." Table 2: principal arterials 1,722 crashes
  (23.27%), minor arterials 1,614 (21.81%).
- Table 3, severity on principal arterials: KA 467 (27.12%), BC 1,152 (66.90%), O 103
  (5.98%). Minor arterials: KA 327 (20.26%), BC 1,196 (74.10%), O 91 (5.64%).
- Table 4, "Pedestrian crossing a midblock (1 if the crash occurred while pedestrian crossing
  at a midblock location, 0 if otherwise) [Principal: 1(n = 1755), 0 (n = 3410); Minor:
  1(n = 1251), 0(n = 3591)]", mean 0.340 principal, 0.258 minor. "Traffic signal light" has
  mean 0.215 principal, 0.165 minor.
- Table 6, principal arterials, midblock indicator in the BC utility: −0.405 (t −3.31) MNL,
  −0.468 (−2.90) RPL, −0.430 (−2.54) RPLHM, −0.461 (−2.70) RPLHMV. Table 5: no midblock term
  in the minor-arterial model.
- Table 8, marginal effects of the midblock indicator on principal arterials: KA 0.0182, BC
  −0.0221, O 0.0040.
- Discussion: "The increased severity can be attributed to the unpredictability of midblock
  crossings, where drivers may not expect pedestrians, leading to higher impact speeds and
  more severe crash outcomes." This is the authors' reading; speeds were not measured.
- Table 8, dark with no streetlight, principal arterials: KA 0.0360, BC −0.0340.

## Defects noticed

- Table 4's counts sum to 5,165 (principal) and 4,842 (minor), not the 1,722 and 1,614
  crashes modelled; the means are taken over those larger counts (1,755 / 5,165 = 0.340), so
  the unit of Table 4 is not the crash and is not stated.
- The text gives the midblock marginal effect on O as "− 0.0040"; Table 8 gives 0.0040, and
  only the table's sign makes the three effects sum to about zero.
- The abstract says that on minor arterials "risk‑taking maneuvers like midblock crossings
  … shape outcomes", but the minor-arterial model has no midblock term.
- The term midblock is not defined; whether it includes marked midblock crosswalks is not said.
- Severity given a crash only. There is no exposure measure, so the paper cannot say whether
  crossing midblock makes a crash more likely.
- The prior finding it cites for higher fatality at midblock (Siddiqui et al. 2006, its
  ref. 85) was not obtained.
