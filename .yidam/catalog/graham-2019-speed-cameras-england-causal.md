---
name: "Graham, Naik, McCoy and Li 2019 — Do speed cameras reduce road traffic collisions?"
description: "PLOS ONE article estimating, with an approximate Bayesian doubly robust (propensity score plus outcome regression) design, the effect of 771 fixed speed camera sites on 30 and 40 mph roads in eight English districts, installed 2002–2004, on personal injury collisions per km, against matched control points."
type: paper
obtained: true
retrieved: 2026-10-02
ttl_days: 1825
location:
  - kind: url
    value: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0221267
    description: "Open-access article (CC BY); printable PDF read in full"
  - kind: identifier
    value: doi:10.1371/journal.pone.0221267
    description: "PLoS ONE 14(9): e0221267, published 16 September 2019"
---

D. J. Graham, C. Naik, E. J. McCoy and H. Li, "Do speed cameras reduce road traffic
collisions?", *PLoS ONE* 14(9): e0221267, 2019. Cited by the page number printed as "n / 15".

## What was read

- **Setting, p. 1.** Fixed cameras detect violations "which can subsequently be punished with
  monetary fines, driver licence disqualification points, or prosecution".
- **Data, pp. 9–10.** "771 camera sites in the following English administrative districts:
  Cheshire, Dorset, Greater Manchester, Lancashire, Leicester, Merseyside, Sussex and the West
  Midlands". Controls were drawn from 4787 randomly sampled network points. Cameras were
  established 2002 to 2004 and the analysis runs 1999 to 2007. The outcome is personal injury
  collisions per km. The focus is "sites with the speed limit of 30 mph and 40 mph".
- **Site selection, p. 10.** UK guidelines required at least 4 fatal and serious collisions and
  8 personal injury collisions per km in the last three years, among other criteria. Annual
  average daily flow is included as a covariate to allow for diverted traffic.
- **Results, p. 11 and Table 2, p. 12.** "Our causal models (OR, IPW and DR) indicate that the
  presence of speed cameras corresponds with an average change in the number of RTCs of -14.4%
  to -15.5%." The doubly robust posterior mean is −14.359 with a 95% credible interval of
  (−21.841, −7.352). The naïve model "finds a higher ATE of -17.6% using the matched sample and
  -33.6% using the unmatched sample".
- **Conclusions, p. 13.** Cameras "do cause a significant reduction in road traffic
  collisions, by as much as 15% on average for treated sites".

## Defects

- Outcome is all personal injury collisions; fatal and serious collisions are not estimated
  separately, and pedestrians are not split out.
- Speed data were unavailable for sites, so the speed criteria for selection are not in the
  propensity model; the authors assume speed distributions match (p. 10).
- The effect is measured at the camera site only; no estimate of effects along the rest of the
  route.
- The camera tolerance and fine level are not stated.
