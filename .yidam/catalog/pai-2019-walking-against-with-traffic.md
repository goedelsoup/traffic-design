---
name: "Pai, Chen, Ma, Wu, Linkov & Ma 2019 — walking against or with traffic, pedestrian fatalities and head injuries in Taiwan's police crash data, 2011–2016"
description: "BMC Public Health 19:1280; 14,382 pedestrians struck while walking along the road in Taiwan's national police crash data, 3,633 facing traffic and 10,749 with their back to it, with stepwise logistic models of death and of head or neck injury. Open-access full text read via Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://doi.org/10.1186/s12889-019-7588-1
    description: "BMC Public Health 19(1) 1280 (10 October 2019); title, authors, volume, issue and article number confirmed with Crossref"
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6785880/fullTextXML
    description: Full text as read (PMC6785880, CC BY 4.0)
---

C-W Pai, P-L Chen, S-T Ma, S-H Wu, V Linkov and H-P Ma. "Walking against or with traffic?
Evaluating pedestrian fatalities and head injuries in Taiwan". *BMC Public Health* 19 (2019)
1280.

## What was read

The whole text and Tables 1–4. Figure 1, the sample flow chart, was not read as an image.

- **Data (Methods).** The Taiwan National Traffic Crash Dataset, 2011–2016, from police
  records. "Victims who die within 24 h as a result of an accident are classified as cases of
  fatality". Of 98,269 pedestrian casualties, those crossing (83,208) and those struck by
  bicycles (321) were dropped, then 679 with missing data: "14,382 pedestrian causalities
  remained. Of the 14,382 pedestrian casualties, 3633 were walking against traffic and 10,749
  were walking with traffic, respectively."
- **Rural is a speed limit (Methods).** "rural: roadways with speed limits of ≥51 km/h; urban:
  roadways with speed limits of ≤50 km/h".
- **Table 1.** Fatal: with traffic 167 of 10,749 (1.55%), against traffic 32 of 3,633 (0.88%),
  p = 0.002. Unlit darkness 818 casualties, 18 fatal (2.20%).
- **Table 2 (fatal against injured).** With traffic adjusted odds ratio 2.21 (95% CI 1.20–4.08). Large vehicle
  as crash partner 3.13 (2.10–4.67); unlit darkness 2.66 (1.43–4.97); pedestrian 65 or older
  8.72 (2.73–27.79).
- **Table 3 and 4 (head or neck injury).** With traffic 11.15% against 9.99%; back to traffic
  "AOR = 1.26; CI = 1.03–1.54".
- **Context (Background).** "In Taiwan, pedestrians are advised to walk facing traffic". The
  authors cite a Finnish study in which walking against traffic "resulted in a 77% decrease in
  the number of pedestrian crashes"; that study was not read here.
- **Limitations (Discussion).** No pedestrian alcohol data, and no exact crash locations: "Data
  on the exact locations of crashes would have enabled us to obtain additional roadway
  characteristics such as the presence of sidewalks."

## Defects noticed

- **Severity, not risk.** Only struck pedestrians are in the data. Nothing counts how many
  people walk each way, so the paper says how badly, not how often.
- **No footway data.** The paper recommends walking against traffic where there is no
  sidewalk, but cannot tell which crashes happened where there was one.
- **The fatal count differs.** The text gives 164 fatal with traffic, Table 1 gives 167. 167 +
  32 = 199, the table's total.
- **Stepwise selection.** Variables entered by chi-squared screening at p < 0.2 and stepwise
  logistic regression; the confidence intervals do not allow for that selection.
- **Interaction claims are not modelled.** The Discussion says the with-traffic effect "is more
  pronounced on reduced-visibility streets", but Tables 2 and 4 show main effects only; no
  interaction term is reported.
