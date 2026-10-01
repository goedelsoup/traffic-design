---
name: "Itzkowitz et al. 2026 — Road traffic crashes after the Congestion Relief Zone in New York City"
description: "A research letter using difference-in-differences over 36 zone-months (Manhattan south of 60th Street against the rest of Manhattan, January 2024 to June 2025): police-reported crashes in the tolled zone fell relative to control (IRR 0.92, 95% CI 0.87–0.97), driven by crashes without injury (0.89, 0.81–0.98); injury, serious-injury, pedestrian and cyclist crash IRRs of 0.94–0.98 all had intervals spanning 1."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC13537840
    description: Europe PMC full text (PMC13537840), read in full via the fullTextXML endpoint
  - kind: url
    value: https://doi.org/10.1093/aje/kwag090
    description: publisher DOI
---

N. G. Itzkowitz, L. Roberts, G. Li, A. G. Rundle, J. C. Pressley, K. G. Burford, S. Zadey,
A. Whalen, B. Bushover and C. Morrison, "Road traffic crashes after implementation of the
Congestion Relief Zone in New York City." *American Journal of Epidemiology* 195(9) (2026)
2487–2490, published online 5 June 2026. Authors, title, journal, volume, issue, pages and
date are from Crossref; author initials are from the full text.

## What was read

The whole letter: Introduction, Methods, Results, Table 1, Discussion and references. The
online supplement (Table S1, Figure S1) was not read.

- **Scheme.** Tolling began on 4 January 2025 and covers "all local streets and avenues in
  Manhattan south of 60th Street", a "roughly 8 square-mile" zone. Drivers entering it "are
  charged between $1.05 and $21.60 depending on the type of vehicle and time of day."
  (Introduction)
- **Design.** "a difference-in-difference design" over "36 zone-months, wherein the CRZ was
  the treated spatial area and the remainder of local roads in Manhattan provided an
  untreated control zone"; pre-period January–December 2024, post-period January–June 2025.
  Outcomes are monthly counts of police-reported crashes from NYC Open Data, modelled with
  Poisson regression and cluster-robust SEs by month. (Methods)
- **Counts.** "an average of 549 crashes per month within the CRZ and 502 crashes per month in
  the control zone" before; "496 … within the CRZ and 492 … in the control zone" after.
  (Results)
- **Table 1** (control pre, CRZ pre, control post, CRZ post; IRR, 95% CI):
  - total crashes 6018, 6591, 2954, 2978; 0.92 (0.87–0.97);
  - injury or fatality 2391, 2782, 1126, 1264; 0.96 (0.88–1.06);
  - serious injury or fatality 245, 266, 100, 102; 0.94 (0.71–1.24);
  - pedestrian injury or fatality 722, 964, 349, 448; 0.96 (0.83–1.12);
  - cyclist injury or fatality 594, 825, 299, 405; 0.98 (0.81–1.18);
  - not involving injury or fatality 3627, 3809, 1828, 1714; 0.89 (0.81–0.98).
- **Sensitivity.** Staten Island and Boston as alternative controls "yielded results
  comparable to our initial findings (Table S1)". (Results)
- **Mechanism, conjectured.** "vehicles within the CRZ are travelling faster than they did
  previously" is inferred from shorter travel times, and "denser traffic may cause
  'cushioning' during a crash". Neither speed nor density was measured. (Discussion)

## Defects noticed

- The Results say injury, pedestrian and cyclist crashes "showed a similar reduction", yet
  every one of those intervals spans 1. The Discussion's "downward trends" is the safer
  reading.
- No exposure measure. Counts are not divided by vehicle-kilometres or by pedestrian and
  cyclist volumes, so a fall in crashes per month cannot be split into fewer vehicles and
  lower risk per vehicle.
- The post-period is January–June only, against a full pre-year, so seasonality is handled
  only by the assumption that it is the same in both zones.
- Fatalities are pooled with serious injuries; no fatal-only result is given.
- Six months of follow-up, one city, and spillover into the control zone is acknowledged but
  not estimated in the main model.
- The checks hold: each injury row plus its complement sums to the total (2391 + 3627 = 6018
  and so on), and the crude ratio (2978/6591)/(2954/6018) is 0.92.
