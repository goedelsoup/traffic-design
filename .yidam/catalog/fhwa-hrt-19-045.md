---
name: "FHWA-HRT-19-045 — safety evaluation of pedestrian countdown signals"
description: "Srinivasan et al. 2019, an Empirical Bayes before-after evaluation of pedestrian countdown signals at 115 intersections in Charlotte and 218 in Philadelphia, with crash modification factors for total, injury, rear-end, angle and pedestrian crashes."
type: report
obtained: true
retrieved: 2026-10-02
ttl_days: 1825
location:
  - kind: url
    value: https://www.fhwa.dot.gov/publications/research/safety/19045/19045.pdf
    description: "FHWA report PDF, November 2019; abstract, executive summary Table 1 (p. 1), literature review (pp. 3 to 5), data section, results Table 22 (p. 31) and limitations (p. 35) read; the PDF's embedded title metadata names a different report"
  - kind: url
    value: https://www.fhwa.dot.gov/publications/research/safety/19045/index.cfm
    description: "FHWA landing page"
---

R. Srinivasan, B. Lan, D. Carter, S. Smith, K. Signor and B. Persaud, *Safety Evaluation of
Pedestrian Countdown Signals*. FHWA-HRT-19-045, Federal Highway Administration, November 2019.

## What was read

- **Design.** "A before–after empirical Bayes analysis was performed using data from 115 treated
  intersections in Charlotte, NC, and 218 treated intersections in Philadelphia, PA. The
  evaluation also included 136 reference intersections in Charlotte, NC, and 597 reference
  intersections in Philadelphia, PA." Two further cities were dropped "because of unknown PCS
  installation dates, lack of pedestrian volume counts, and crash data reliability concerns".
  Philadelphia installed countdowns from 2008 to 2011.
- **CMFs (Table 1, p. 1; Table 22, p. 31).** Observed after-period crashes, EB expected, CMF (SE):

  | Crash type | Observed | Expected | CMF | SE |
  |---|---|---|---|---|
  | Total | 4,499 | 4,885.8 | 0.921* | 0.017 |
  | KABC | 2,257 | 2,283.8 | 0.988 | 0.026 |
  | Rear-end | 1,542 | 1,761.3 | 0.875* | 0.027 |
  | Angle | 927 | 901.9 | 1.027 | 0.042 |
  | Pedestrian | 397 | 434.9 | 0.912# | 0.055 |

  "*CMF is statistically significant at the 95 percent confidence level. #CMF is statistically
  significant at the 90 percent confidence level." The pedestrian result "was statistically
  significant at the 90 percent confidence level, which may be regarded as a reasonable standard
  for such rare crash types."
- **By leg count (p. 31).** "Three-leg intersections: CMF = 0.843 and SE of CMF = 0.132" and
  "Four-leg intersections: CMF = 0.922 and SE of CMF = 0.060", for pedestrian crashes; neither
  significant.
- **Literature review, behaviour (p. 4).** Summarising Zegeer and Huang (Lake Buena Vista, two
  treated and three comparison intersections): "While more pedestrians began crossing during the
  flashing DON'T WALK signal when the PCS was present, this change in behavior had little effect
  on the ability of pedestrians to finish crossing the intersection in time." That source was not
  read.
- **Limitations (p. 35).** "Minor road AADT data were not available in Philadelphia, PA, for most
  of the intersections". Philadelphia "did not have specific pedestrian volume counts for most of
  its intersections, and the pedestrian volumes were estimated based on information on the
  pedestrian activity within a particular zone."

## Defects

- **Before condition.** Whether every treated site had a conventional pedestrian signal before,
  and whether clearance timings changed with the countdown, was not checked here.
- **Pedestrian exposure.** Estimated by zone in Philadelphia, which held about two-thirds of the
  treated sites.
- **90% only.** The pedestrian CMF's 95% interval, about 0.80 to 1.02, includes no change.
