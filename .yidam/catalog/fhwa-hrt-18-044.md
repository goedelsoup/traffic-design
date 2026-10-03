---
name: FHWA-HRT-18-044 — LPI and protected left-turn safety evaluation
description: Goughnour et al. 2018, Empirical Bayes before–after evaluations of leading pedestrian intervals at 105 sites in Chicago, New York City and Charlotte, and of added protected or protected/permissive left-turn phasing at 148 sites in Chicago, New York City and Toronto; results and conclusions of both read.
type: report
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.fhwa.dot.gov/publications/research/safety/18044/18044.pdf
    description: FHWA report PDF (abstract, literature review, data section, left-turn results pp.57–60, LPI results pp.61–63 and conclusions read)
---

E. Goughnour, D. Carter, C. Lyon, B. Persaud, B. Lan, P. Chun, I. Hamilton and K. Signor,
*Safety Evaluation of Protected Left-Turn Phasing and Leading Pedestrian Intervals on Pedestrian
Safety*. FHWA-HRT-18-044, October 2018.

**What was read:** the abstract, the literature review (pp.8–9), the data section (p.28), the
left-turn phasing results (pp.57–60), the LPI results (pp.61–63) and the conclusions (pp.68–69).
- **Sites.** "56 treated sites in Chicago, 42 treated sites in NYC, and 7 treated sites in
  Charlotte". Also: "NYC typically provides 7 s for the LPI" (p.28).
- **Method.** Empirical Bayes before–after.
- **Table 40** (p.62), all cities, vehicle–pedestrian crashes: EB expected 581.44, observed 507,
  CMF 0.87, SE 0.05, significant at 95%.
- **By city** (pp.61–62):
  - Chicago 0.81 (SE 0.070, significant);
  - NYC 0.91 (SE 0.062, not significant);
  - Charlotte 0.54 (SE 0.38, not significant).
- **Conclusions** (p.69). LPIs reduce "vehicle–pedestrian crashes by approximately 13 percent".
  Also: "The LPI results did not lead to any particular guidance on implementation."
- **Interval lengths by city** (data section, read 2026-10-03). "Chicago typically provides a
  period of 3 s for the LPI" (p.21); "NYC typically provides 7 s for the LPI" (p.28);
  "Charlotte typically provides a period of 3 to 10 s for the LPI" (p.31). In all three
  cities the LPIs were retrofits where pedestrian signal heads already existed (pp.21, 31).
- **No site-level functions** (p.63). The team "explored the potential for developing
  CMFunctions that would relate the effect of major site characteristics on the effectiveness
  of the LPI. However, the low magnitude of the sample size available led to convergence
  issues, and the team was unable to develop any meaningful functions for any of the studied
  crash types."
- **Cities compared** (p.69). "There were clear differences in some aspects of the treatment
  cities used in the evaluation; for instance, NYC almost entirely prohibits RTORs, and Chicago
  allows RTORs in most cases, but the results for each city were similar. NYC also had
  generally higher pedestrian volumes than Chicago (sometimes by a factor of 3 to 4), but
  again, the effect of LPIs were similar." Interval length is not among the differences named.

## Protected left-turn phasing (pp.57–60)

- **Sites.** "27 treated sites in Chicago, 7 treated sites in NYC, and 114 treated sites in
  Toronto". The evaluation "grouped protected/permissive phasing with protected-only phasing";
  "A majority of the treated sites assembled for this study were converted from
  permissive-only to protected/permissive left-turn phasing." (Executive summary, Ch. 1.)
- **Tables 32–35**, CMF (SE); * significant at 95%:

  | | Vehicle–pedestrian | Vehicle–vehicle | Vehicle–vehicle injury |
  |---|---|---|---|
  | Chicago (68 of 70 approaches protected/permissive) | 1.136 (0.146) | 1.031 (0.040) | 0.890 (0.079) |
  | NYC (8 of 9 approaches fully protected) | 0.718 (0.196) | 0.672* (0.110) | 0.788 (0.153) |
  | Toronto (134 of 136 approaches protected/permissive) | 1.106 (0.061) | 1.025 (0.011) | 0.951* (0.020) |
  | All cities | 1.091 (0.066) | 1.023 (0.016) | 0.942* (0.028) |

  All cities, vehicle–pedestrian: EB expected 395.39, observed 432.
- NYC: "only NYC had a citywide prohibition on RTORs", and its sites "were dominated by
  conversion to protected only". Toronto: "Canada allows variations of left-turn priority and
  signal phasing (i.e., flashing circular green) not allowed or used in the United States."
- **CMFunction** (Figure 17, Table 36): CMF = exp(a)·PEDVOL^b with a = 1.4179 (SE 0.4243),
  b = −0.1645 (SE 0.0541), PEDVOL the 24-h crossing volume. "the predicted CMF is less than
  1.0 for values of 24-h crossing volumes of approximately 5,500 and above." But "the CMF
  estimates derived for a given level of pedestrian volume should not be considered robust".
- Authors' explanation for an increase at low volumes, "only speculative": pedestrians "not
  obeying the “do not walk” signal during the protected left-turn phase, and/or left-turning
  vehicles are turning left at too high a rate of speed immediately after their protected phase
  is over and pedestrians have begun to cross."
- Literature review (p.8): an earlier NYC study of 95 intersections found "a statistically
  significant 43-percent reduction in pedestrian crashes", with "the lack of exposure data" as
  an admitted limitation. That study was not read.

## Defects (left-turn evaluation)

- **Two treatments pooled.** Protected-only and protected/permissive are combined, and the only
  city dominated by protected-only (NYC) has 7 sites and a citywide RTOR ban.
- **No pedestrian result reaches significance**, by city or combined.
- **The volume dependence has no standard error.** The authors say so themselves.
- **Left-turn pedestrian crashes not reported apart.** The target is "Vehicle–pedestrian
  crashes (all severities combined)" (Ch. 2); no result is given for pedestrians struck by a
  left-turning vehicle alone.