---
name: Zhu 2025 — Stopping for right-turning large vehicles in Nanjing
description: "Video conflict study at four signalized intersections in Jiangning District, Nanjing: 288 conflicts between right-turning large vehicles and pedestrians or non-motorized road users, two sites with green barriers and danger-zone signs against two controls, severity by K-means and a binary logit. Read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12380282/fullTextXML
    description: Europe PMC full text (PMC12380282), CC BY, as read
  - kind: url
    value: https://doi.org/10.1371/journal.pone.0319115
    description: publisher DOI
---

Y. Zhu, "Assessment of the stopping for right-turning large vehicles policy in Nanjing:
Effectiveness and determinants." *PLOS One* 20(8) (2025) e0319115. Author, title, journal,
volume, issue and date (26 August 2025) are from Crossref.

**What was read:**
- **Policy** (Introduction): cities including Nanjing pilot a rule that large trucks
  entering the intersection stop "to observe, to ensure the safety of the intersection and
  then drive slowly through", with a fine of 200 yuan and 3 points. In Nanjing in 2021, 37
  right-turn crashes involving large trucks caused 24 deaths and 15 injuries, "approximately
  35% of all large-truck accidents that year" (citing a source not read).
- **Data** (§2.1): UAV and roadside video at four signalized intersections, each with one
  right-turn-only lane per direction, "during morning and evening peaks over two days".
  Two intersections "with safety measures (green barriers and danger zone signs)" were the
  experimental group, two were controls. "There are a total of 288 conflict data, of which
  144 are in each of the experimental and control groups."
- **Metrics** (§2.2.1): minimum TTC, DST3 (deceleration needed when 3 s from meeting) and
  PET, for both orders of passage.
- **Severity** (§2.2.2, §3.1): K-means with K = 3 and K = 2, run separately for each group
  (Tables 4–5). With K = 3, serious conflicts were 48% in the control group and 28% in the
  experimental group (Fig. 4). Silhouette 0.61 for K = 2 against 0.57 for K = 3.
- **Cluster centres** (§3.1.1 "Clustering centers K = 3"; Tables 4–5, both titled
  "Clustering threshold"). TTC/s, DST3/(m/s²), PET/s. K = 3, control: minor 3.61, 0.58,
  4.38; general 0.65, 2.01, 4.22; serious 0.57, 3.24, 2.08. Experimental: minor 1.67, 1,
  2.43; general 0.59, 2, 4.94; serious 0.3, 3.06, 2.36. K = 2, control: general 3.32, 0.67,
  4.42; serious 0.59, 2.51, 2.82. Experimental: general 1.34, 1.36, 2.34; serious 0.48, 3.2,
  2.12.
- **Site means** (Table 6): mean PET 2.72–3.60 s, mean DST3 1.90–3.01 m/s², mean TTC
  0.58–1.48 s across the four intersections.
- **Road users** (Table 2): pedestrians 11, bicycles 11, "Electric car" 149 (87.4%);
  failure to yield 45 (26.1%), slow down and give way 110 (64.2%), stop and give way 16
  (9.7%); crossing within the zebra 34 (19.9%).
- **Logit** (§3.2, Table 7): four of 18 variables significant at p < 0.05. Entry
  non-segregation B 0.597, OR 1.816 (1.134–2.908); yield B 0.897, OR 2.453 (1.137–5.294);
  crossing within the zebra B −1.662, OR 0.19 (0.052–0.695); stop-line speed B 0.277,
  OR 1.319 (1.024–1.699). The policy variable was not significant.
- **Limits** (§5): four intersections in one district; no enforcement or compliance data.

**Defects:**
- Table 2's frequencies sum to 171, not 288 or 144; the logit's sample is not stated.
- Severity clusters were fitted separately for each group, so "serious" has different
  thresholds in the two groups (control TTC 0.57 s, experimental 0.30 s at K = 3), and the
  48% against 28% does not compare like with like.
- §3.1.2 says severe conflicts are "significantly lower in the control group, which accounts
  for 74%", against 49% in the experimental group, which contradicts itself.
- "Yield" is coded 0 = failure, 1 = slow down, 2 = stop, yet the positive coefficient is read
  as failure to yield raising severity; the direction of the outcome coding is not stated.
- The stop-line speed has no unit; the conclusions read it as "stop-line speeds >15km/h".
- §4.2.1 reports "145% higher severity odds when both factors coexisted (p < 0.01)" from an
  interaction model that is not shown.
- Whether the control intersections were outside the stopping rule, or only lacked the
  barriers and signs, is not clear.
- The "Electric car" category is presumably e-bikes; the translation is loose throughout.
- Tables 4–5 are titled "Clustering threshold" but hold cluster centres (§3.1.1), so they
  give no cut-off between classes.
- The model appendices S1–S3 were not read.
