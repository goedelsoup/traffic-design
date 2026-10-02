---
name: "Masinick, Teng and Orochena 2014 — The impact of rubbernecking on urban freeway traffic"
description: "Loop-detector study of 840 freeway crashes on the Hampton Roads system in 2000: how many raised occupancy in the opposite, unblocked direction, a binary logit for which did, and a regression of the opposite-direction delay on duration, median barrier and volume-to-capacity ratio. Read in full from the publisher's open-access PDF."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://doi.org/10.4236/jtts.2014.41012
    description: publisher DOI; full article PDF from scirp.org (paperID 42488), CC BY 4.0, as read
---

J. Masinick, H. Teng and N. Orochena, "The Impact of Rubbernecking on Urban Freeway Traffic."
*Journal of Transportation Technologies* 4(1) (2014) 116–125. Details from Crossref and the
title page. The analysis appears to be that of Masinick and Teng's 2004 University of Virginia
report *An Analysis on the Impact of Rubbernecking on Urban Freeway Traffic*, which was not
obtained.

## What was read

The whole article, pp. 116–125.

- **Data (§1, §3.1, §4.1).** About 10 miles of I-64 and part of I-264 in Hampton Roads,
  Virginia, with loop detectors; incident log and one-minute detector data for 2000. "36,769
  total incidents occurred in the Hampton Roads freeway system in the year 2000, with 2175
  being accidents." The analysis "was based on the 840 accidents with sufficient incident data
  information." Location codes cover "a section of roadway typically two miles long".
- **How impact was judged (§3.2, §4.2).** By "visual examination" of occupancy against time
  of day in each direction; "Typically, a sharp increase of occupancy occurs soon after the
  accident begins." Accidents overlapping other incidents were dropped.
- **Barriers (§2.1, Figure 2).** Segments with guardrail and grass median, "standard 107 mm
  (42-inch) concrete barriers", and "double-stacked concrete barriers". The 107 mm is the
  paper's conversion error for 1,070 mm.
- **Counts (Table 1).** Of 840 accidents, 201 (23.9%) had a significant occupancy impact in
  the accident's direction, 102 (12.1%) in the opposite direction, and 84 (10.0%) in both.
- **Likelihood model (Table 2).** Binary logit on 840 observations: constant −4.392 (t
  −6.662), peak −3.275 (t −6.658), weather −0.980 (t −2.327), barrier −0.477 (t −1.108),
  weekday 5.172 (t 8.507). Table 3: of 84 actual impacts, 70 predicted; 783 of 840 classified
  correctly.
- **Delay (§4.3, Table 4).** Opposite-direction delay by cumulative curves for the 84
  accidents with impacts in both directions: "Delay calculations resulted in a range of 3.6
  veh∙hr to 590.0 veh∙hr." "78.5% of the delays fall between 0 and 150 veh∙hr"; "Only 12% of
  the delays were over 200 veh∙hr." Regression on log delay: duration 0.0196 (t 8.995),
  barriers −0.257 (t −1.414), V/C 0.728 (t 1.292); R² 0.530, 84 observations.
- **Conclusions (§5.1).** "the average delay caused by rubbernecking in the opposite
  direction was 107 veh∙hr." "Barriers are an effective way to reduce the likelihood of
  rubbernecking in the opposite direction and the delay caused by the rubbernecking."

## Defects noticed

- **The barrier effect is not significant, but is reported as if it were.** Its t values are
  −1.108 and −1.414. The authors themselves note that "“barrier” was not as significant as
  other variables" (§5.2). Yet §5.1 calls it "a significant contributor".
- **Counts do not reconcile.** Table 1 has 102 accidents with an opposite-direction impact,
  but Table 3's actual positives and the delay sample are the 84 with impacts in both
  directions. The 18 with an opposite-only impact drop out unexplained.
- **"about 10% of accidents were caused by rubbernecking"** (§5.1) inverts the finding: 10%
  of accidents caused an opposite-direction impact.
- **Table 4 is titled "Results of a binary logit model"** but holds the linear regression.
- **Impact judged by eye from occupancy plots,** with locations known only to a two-mile
  section. During peaks, when occupancy is already high, a rise is harder to see, which may
  explain part of the "peak" coefficient.
- **The weekday coefficient is very large.** With the constant, it implies an off-peak
  weekday accident in fair weather without barrier had about a two-in-three chance of an
  impact, against about one in a hundred at the weekend. Volume, not curiosity, may be what
  it measures, as the authors suggest.
- **Opposite-direction delay is attributed wholly to rubbernecking.** No check is made for
  responders crossing, debris, or lane closures on the opposite side.
- **One freeway system, one year, data from 2000;** the 107 veh·h mean has no dispersion
  given.
