---
name: "Cohn et al. 2020 — Red light camera interventions for reducing traffic violations and traffic crashes: A systematic review"
description: "Campbell Systematic Reviews 16(2):e1091; update of the earlier Cochrane review, pooling controlled before–after and time-series evaluations of red light cameras (38 studies, 41 analyses) for violations and for crashes by type and severity; read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8356316/fullTextXML
    description: Europe PMC full-text XML (PMC8356316), CC BY 4.0, as read
  - kind: identifier
    value: doi:10.1002/cl2.1091
    description: publisher DOI
---

E. G. Cohn, S. Kakar, C. Perkins, R. Steinbach and P. Edwards, "Red light camera interventions
for reducing traffic violations and traffic crashes: A systematic review." *Campbell Systematic
Reviews* 16(2), e1091, June 2020. Details from Crossref. The XML has no page numbers, so
locations are by section and table. Forest plots are images and were not read.

## What was read

The whole review: abstract, methods, results (§5.3), mechanisms and moderators (§5.4–5.5),
discussion and conclusions; the study characteristics appendix skimmed.

- **Scope (Abstract).** "Full‐text review of these works identified 28 primary studies meeting
  the inclusion criteria, in addition to the 10 studies identified in the prior Cochrane
  review. Because several of the primary studies reported on multiple independent study
  areas, this report evaluates 41 separate analyses." Designs were randomized or quasi-random
  trials, "a controlled before‐after design, or a controlled interrupted time series".
  Studies combining cameras with "speed cameras or enhanced police enforcement, were
  excluded".
- **Table 3, "Summary of overall effect estimates"** (ES, 95% CI, I², studies and estimates):
  - total crashes 0.98, 0.91–1.07, 90.4, 20 (23);
  - total injury crashes 0.80, 0.68–0.95, 93.1, 15 (16);
  - PDO crashes 1.05, 0.92–1.20, 86.6, 6 (6);
  - total RLR crashes 0.53, 0.28–1.02, 98.4, 6 (7);
  - right angle crashes 0.76, 0.65–0.90, 94.0, 12 (14);
  - right angle injury crashes 0.71, 0.58–0.86, 59.1, 6 (7);
  - rear end crashes 1.19, 1.09–1.31, 85.9, 16 (18);
  - rear end injury crashes 0.99, 0.80–1.23, 55.5, 7 (8);
  - rear end RLR crashes 1.06, 0.66–1.69, 82.5, 3 (4).
- **Red light running crashes (§5.3.1).** Excluding the Council Bluffs outlier, "the estimated
  reduction in crashes dropped by over half to 18%, which was now significant (95% CI; 25–11%
  decrease)".
- **By country (§5.3.1, §5.3.2, §5.3.4).** Australia, total injury crashes "a decrease in
  injury crashes of 15% (95% CI; 23–6% decrease)"; right angle injury crashes "a significant
  43% decrease (95% CI: 53–32% decrease)"; rear end crashes "a significant increase of 10%
  (95% CI: 0–22% increase)". United States, rear end crashes "a significant 22% increase in
  rear end crashes (95% CI: 8–39% increase)".
- **Violations (§5.3.5).** "Three studies estimated the effect of RLCs on the number of red
  light violations, although only two of these […] reported CI/ SE s." Arup 1992 "reported a
  significant decrease of 61% (95% CI: 50–70% decrease), while Retting et al. ( 1999a )
  reported a nonsignificant decrease of 47% (95% CI: 83% decrease–66% increase)".
- **Bias subgroups (§5.3.6).** "studies that had a low risk of bias in terms of controlling for
  confounders were found to report a greater increase in rear end crashes than studies with a
  high risk of bias. Studies with low risk of bias due to control of confounding reported a
  nonsignificant decrease in right angle crashes". Also, "studies accounting for regression to
  the mean tended to report more moderate decreases for right angle injury crashes".
- **Mechanism (§5.4).** "the primary mechanism by which RLCs may reduce RLR is deterrence".
- **Signal timing (§5.5.2).** The review cites, without pooling, that longer yellow intervals
  were "associated with a 36% decrease in red light violations" (Retting, Ferguson and Farmer
  2008).
- **Conclusions (Abstract).** "RLCs may be effective in reducing red light violations and are
  likely to be effective in reducing some types of traffic crashes, although they also appear
  linked to an increase in rear end crashes."

## Defects noticed

- **Two intervals for right angle crashes.** §5.3.2 gives the 24% reduction a "95% CI; 45–10%
  decrease"; §5.3.7 and Table 3 give 35–10% (0.65–0.90).
- **"No evidence of heterogeneity" with p < .001.** For Australian injury crashes the text
  gives "I 2 = 4.8%, p < .001", and for Australian total crashes "I 2 = 0%, p < .001" (§5.3.1).
  A p-value that small would be evidence of heterogeneity; one of the two figures is wrong.
- **Pooled across very unlike studies.** I² is 85–98% for most outcomes (Table 3), so a pooled
  ratio is an average over effects that differ in direction, not one effect.
- **Violations are barely measured.** The violation result rests on two studies with
  intervals, one of them not significant (§5.3.5), though the plain language summary says
  cameras "can reduce red light running".
- **Bold lost.** Table 3 marks significance in bold, which the XML does not carry; significance
  here is read from the intervals.
- **The better-controlled studies show less.** The right angle reduction is not significant in
  the studies at low risk of confounding (§5.3.6), and the rear end increase is larger.
