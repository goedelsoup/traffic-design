---
name: Sobreira & Hellinga 2025 — spatial transferability of pedestrian expansion factors at signalised intersections
description: "A year (April 2023 – March 2024) of camera-based continuous pedestrian counts at 188 signalised intersections in Waterloo Region, Toronto and Milton (Ontario) and Pima County (Arizona); tests how well 8-hour counts expanded with factors from another jurisdiction estimate annual average daily pedestrian traffic. Main text read in full; appendix (Figure A1, Tables A1–A3) not read."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://doi.org/10.1177/03611981251350639
    description: DOI; title, authors, volume, issue, pages and date confirmed with Crossref
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13046250/fullTextXML
    description: Europe PMC full-text XML (PMC13046250), as read; CC BY 4.0
---

Lucas Tito Pereira Sobreira and Bruce Hellinga. "Spatial Transferability of Expansion Factors
for Estimating Pedestrian Volume at Intersections." *Transportation Research Record* 2679(11),
939–956 (2025). University of Waterloo. The XML has no page numbers; places are given by
section and table.

**Data (Data section; Table 1)**
- Camera-based continuous-count (CC) stations, "all located at signalized intersections",
  April 1, 2023 – March 31, 2024. Days kept if at least 72 of 96 15-min intervals registered a
  motor vehicle; daily volumes outside 1.5 × IQR per site-month dropped. Mean 359 days per site,
  minimum 242.
- AADPT, mean (SD; min–max): Waterloo 101 sites, 852 (1,152; 16–6,146); Toronto 34 sites,
  14,282 (10,557; 1,283–33,629), 19 of them downtown; Milton 33 sites, 350 (265; 26–1,124);
  Pima County 20 sites, 52 (50; 16–202), none in Tucson.

**Method**
- Short-term counts (STCs) are 8 hours: "7–9 a.m., 11 a.m.–2 p.m., and 3–6 p.m."
- Day-of-week-of-month (DOWOM) expansion factor = AADPT ÷ mean 8-h volume for that weekday and
  month (Equations 1–2).
- "Candidate days": "non-holiday Tuesdays, Wednesdays, and Thursdays during April, May, June,
  September, October, and November for the Ontario sites" (Results).
- Ratio 24/8 method: one-day 24-h counts at five sites give a single 24/8 ratio, repeated 100
  times — the "worst-case scenario".

**Factor groups (Steps 1–3 overview)**
- Waterloo and Toronto: "#1: multipurpose sites with relatively constant pedestrian activity
  throughout the year; ... #2: commuter sites with reduced volumes on weekends; and ... #3:
  sites primarily affected by schools, showing reduced activity on weekends and during school
  holiday months." Milton had only #1 and #3; Pima County's groups differed.

**Accuracy (Tables 2, 7)** — MAPE of AADPT from one 8-h candidate-day count
- From the site's own factors (best case): Waterloo 15.5%, Toronto 7.9%, Milton 16.9%, Pima 26.1%.
- Single average factor, own jurisdiction: Waterloo 26.0%, Toronto 19.1%, Milton 31.2%.
- Ratio 24/8: Waterloo 36.8%, Toronto 26.0%, Milton 48.8%, Pima 66.8%.
- School sites, single factor: 36.5%, 32.4%, 40.8%; ratio 24/8: 53.5%, 47.0%, 71.3%.
- Transferred between Ontario jurisdictions: "an average absolute increase in MAPE across the
  three jurisdictions of just 2.3%, which corresponds to a relative increase of 8.7%" (Table 4).
- From Pima County to Ontario: "MAPE varied from 71.2% to 97.9%".
- By volume (Table 6, Waterloo target): MAPE 41.9/36.8% under 150 per day, 26.9/23.4% over
  1,000 (Toronto/Milton base). Crowd-sourced data: 151% and 71%.

**Expansion factors (Table 9, single factor, candidate days)**
- Waterloo 1.286–1.921; Toronto 1.461–1.854; Milton 1.249–1.966. Highest in November (Tuesday
  1.921, 1.854, 1.966).

**Defects and reading notes**
- The AADPT is an average over all days, weekends included, so an expansion factor mixes the
  share of the day inside the 8 counted hours with the ratio of a midweek day to the average
  day; the paper does not separate them. (Reader's note.)
- Errors are relative (MAPE), which the authors note inflates error at low-volume sites.
- "Similar" jurisdictions are all within about 100 km in southern Ontario (authors' caveat).
- The 2.78 and 8.42% summary figures were checked against Table 2 and agree.
