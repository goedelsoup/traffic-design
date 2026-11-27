---
name: "Li, Klavins, Xu, Zafri & Stern 2024 — Identifying built environment factors influencing driver yielding behavior at unsignalized intersections"
description: "3,314 naturalistic pedestrian–driver interactions on video at 18 unsignalized intersections in Minnesota, summer 2021, with yielding rates and pedestrian counts by site and a stepwise logistic model of built-environment factors. arXiv preprint v2, with an open dataset under the MIT licence; read in full, and the per-site table analysed here."
type: paper
obtained: true
retrieved: 2026-11-27
ttl_days: 1825
location:
  - kind: url
    value: https://arxiv.org/pdf/2312.15113v2
    description: "arXiv preprint, version 2 (18 October 2024); read whole as extracted text"
  - kind: identifier
    value: arXiv:2312.15113
    description: "arXiv identifier"
  - kind: url
    value: https://github.com/tianyi17/pedestrian_yielding_data_MN
    description: "Open interaction dataset (ped_yielding_data_final_TRB.xlsx), MIT licence; not reanalysed row by row"
---

Tianyi Li, Joshua Klavins, Te Xu, Niaz Mahmud Zafri and Raphael Stern, "Identifying built
environment factors influencing driver yielding behavior at unsignalized intersections: A
naturalistic open-source dataset collected in Minnesota", arXiv:2312.15113v2 (2024). The
dataset is MIT-licensed; the preprint's own licence was not checked, so this entry paraphrases
and gives figures.

## What was read

- **Design** (Methods, Table 1): 18 unsignalized intersections in Minnesota, filmed in daylight
  for one to two weeks each in summer 2021. Three sites had standard crosswalk markings, three
  continental, and twelve none.
- **Yielding** (Table 2): 3,314 interactions, 40.4% with the driver yielding. Site rates ran from
  0% to 70%, and the counted pedestrians from 31 to 1,221 per recording.
  - The three standard-marked sites had 273, 1,056 and 1,221 pedestrians and yielded 64–70%.
  - The twelve unmarked sites had 31–341 pedestrians and yielded 0–43%.
- **The authors' reading** (Results): the table "suggests that locations with higher pedestrian
  volumes tend to have higher driver-yielding rates", and low yielding at quiet unmarked sites
  reflects drivers not anticipating pedestrians.
- **Model** (Table 3, stepwise logistic regression): vehicle speed, crossing width, nearby
  restaurants and bars, parking lots, an opposite-direction yield, and distance to a park and to
  a school were retained. Pedestrian count and group size were not retained, and group size was
  reported as insignificant.

## This corpus's analysis of Table 2

- Rank correlation (Spearman) between a site's pedestrian count and its yielding rate: 0.41
  across all 18 sites, 0.06 across the 12 unmarked sites and 0.83 across the 6 marked ones.
  [inference] Computed here from the table, not by the authors.

## Defects

- **Counts, not rates.** Pedestrians are counted per recording of one to two weeks, so a busy
  site and a long recording look the same.
- **Volume tracks markings.** The busiest sites are the marked ones, so the table cannot
  separate the two.
- **Preprint.** Version 2 had not been peer reviewed when read.
