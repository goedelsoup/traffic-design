---
name: "MnDOT 2024-11 — pedestrian and bicyclist crashes at RRFBs and PHBs in Minnesota"
description: "Saari and Wagner 2024, a naive before-after comparison of non-motorized crashes at 147 rectangular rapid flashing beacon sites and 8 pedestrian hybrid beacon sites in Minnesota, each matched to a comparison site, using crash data from 2006 to 2021."
type: report
obtained: true
retrieved: 2026-10-02
ttl_days: 1825
location:
  - kind: url
    value: https://mdl.mndot.gov/_flysystem/fedora/2024-04/2024-11.pdf
    description: "MnDOT Report 2024-11 PDF, April 2024; method, results Tables 3.2, 3.13 and 3.14 (pp. 6 to 11), discussion (pp. 11 to 12) and conclusions (p. 13) read"
  - kind: url
    value: https://mdl.mndot.gov/items/202411
    description: "MnDOT Library landing page"
---

I. Saari and M. Wagner, *Traffic Safety Evaluation of Pedestrians and Bicyclists at Rectangular
Rapid Flashing Beacons and Pedestrian Hybrid Beacons in Minnesota*. Report MN 2024-11, Minnesota
Department of Transportation, April 2024.

## What was read

- **Design.** 147 RRFB sites and 8 PHB sites, each matched to a comparison site without the
  device. Crashes within 300 ft were counted from 2006 to 2021. The installation year is excluded
  and before and after periods have equal site-years. Before and after counts are compared with
  paired t and Wilcoxon tests, and treatment against comparison changes with Mann-Whitney U
  tests. There is no Empirical Bayes adjustment and no CMF.
- **Table 3.2 (p. 6), RRFB sites.** Non-motorized crashes fell from 149 before to 81 after
  (−46%). Fatal and serious-injury (K+A) non-motorized crashes went from 18 to 15.
- **Table 3.13 (p. 11), RRFB treatment against comparison.** Total non-motorized −44% against
  −48% (p 0.067); pedestrian −31% against −32% (p 0.563); bicyclist −62% against −47% (p 0.229);
  fatal −67% against −63%.
- **Table 3.14 (p. 11), PHB treatment against comparison, 8 sites.** Total −30% against −18%
  (p 0.480); rear-end −29% against −14% (p 0.041); pedestrian −67% against +80% (p 0.027);
  bicyclist −50% against +14% (p 0.891).
- **Interpretation (p. 11).** "as both groups saw similar reductions in crashes this likely
  indicates a broader decrease in crashes rather than anything specific to the treatment or
  control locations."

## Defects

- **Text contradicts table (pp. 11–12).** The text names the significant PHB differences as
  "rear-end and bicyclist crashes". Table 3.14 shows pedestrian (p 0.027), not bicyclist
  (p 0.891).
- **Conclusion contradicts table (p. 13).** The conclusions claim "statistically significant
  reductions in bicycle crashes at RRFB sites". Table 3.13 gives a bicyclist p of 0.229 against
  the comparison sites; the claim can only rest on the before-after test without comparison.
- **Naive before-after.** Without EB, regression to the mean at sites chosen for crash history
  is not removed, though the matched comparison partly offsets common trends.
- **Pandemic years.** After periods include 2020 and 2021, when travel fell. The comparison sites
  share that period.
- **PHB sample.** Eight sites; the pedestrian contrast rests on very few crashes.
