---
name: "Hu et al. 2024 — Critical radius for small-radius curves on two-lane secondary highways"
description: "Radar and stopwatch speed surveys of free-flowing vehicles on two-lane secondary highways in Henan and Shandong, China, at curves of 200 to 800 m radius: power-law fits of 85th percentile curve speed to radius, from which the authors set a critical radius of 600 m for small cars and 550 m for large cars."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC11233945
    description: Europe PMC full text (PMC11233945), read in full via the fullTextXML endpoint
  - kind: url
    value: https://doi.org/10.1016/j.heliyon.2024.e32853
    description: publisher DOI
---

S. Hu, W. Tong, H. Xu and Y. Wu, "Critical radius prediction for small radius curved section of
two-lane secondary highways based on speed characteristics." *Heliyon* 10(12) (2024) e32853,
June 2024. Authors, title, journal, volume, issue, article number and date are from Crossref.
The licence is CC BY-NC 4.0, per the full text.

## What was read

The whole article: Introduction, §2 (methods), §3 (results), §4 (engineering application),
§5 (conclusions) and Tables 1–8. Figures 5–9 (speed profiles, velocity difference ratios and
the fitted curves with their R² values) were seen only as captions.

- **Sites, §2.1 and Table 1.** Two-lane secondary highways in Shandong and Henan; grades −3 to
  3%; design speed 60 or 80 km/h; road width 7.5 to 10.5 m; radii 200 to 1,000 m; 1,000 to
  3,000 vehicles a day. Surveys ran 9:00–11:00 and 15:00–17:00.
- **Free flow, §2.3.** Vehicles with a time headway under 9 s were discarded.
- **Measurement, §2.3.1–2.3.3.** Radar guns gave spot speeds; stopwatches over 100 m sections
  at the start, middle and end of each curve gave curve average speeds, and over 1 km gave
  tangent speeds.
- **Sample, §3.** "Vehicles in this survey were classified into large cars and small cars, both
  with a sample size of 650." Small cars carry 10 persons or fewer, identified by blue plates.
- **Tangent speeds, Tables 3–4.** Small cars mean 74.19 km/h (SD 13.468), 85th percentile
  89 km/h; large cars mean 58.03 (SD 10.725), 85th percentile 67 km/h.
- **Speed profiles, §3.3.** Below 500 m radius, large vehicles "decelerate sharply" entering
  the curve and hold speed through it, a "U" shape; below 600 m, small cars slow to the middle
  and then speed up, a "V" shape. Above 600 m, "drivers have seen the curve as a straight line
  and do not take any deceleration measures."
- **Fits, Tables 5–6 and Eqs. (7)–(8).** Curve V85 for small cars was 64, 67, 73, 79, 84, 88
  and 90 km/h at 200, 250, 300, 400, 500, 600 and 650 m; for large cars, 44.5, 46.8, 53, 57.9,
  66.4, 68.8 and 69. Fitted: V85 = 13.060 R^0.3 (small) and V85 = 5.472 R^0.397 (large), with
  V85 in km/h and R in m.
- **Critical radius, §3.5.** The radius at which the fitted curve speed equals the tangent V85:
  600 m for small cars and 550 m for large cars. "the recommended critical curve radius value
  for small radius curves is 600 m."
- **Check, §4 and Table 7.** Shandong data at 200 to 800 m: mean relative errors 4.30% (small)
  and 3.52% (large), maximum 4.92% and 4.65%. Measured small-car V85 was 85, 87, 91 and 93 km/h
  at 600, 650, 700 and 800 m.
- **Scope, §5.** The results "are only applicable to secondary roads in plain areas"; grade,
  surroundings and driver psychology were not studied.

## Defects noticed

- **The check undercuts the threshold.** On the Shandong roads, small-car V85 at 700 and 800 m
  (91 and 93 km/h) exceeds the 89 km/h tangent V85, and the fitted curve itself keeps rising
  past 600 m (93.2 and 97.0 km/h at 700 and 800 m by Eq. 7). A power law has no plateau, so the
  critical radius is where the fit crosses one pooled tangent speed, not a radius beyond which
  speed stops depending on radius. This is the reader's reading of Table 7 and Eq. (7).
- **Duplicates were removed.** §3.3: "the duplicate speed values in the data were eliminated".
  Dropping repeated values from a speed sample distorts its percentiles. The paper does not say
  whether the V85 values in Tables 5–6 were computed before or after this step.
- **One tangent speed for all sites.** The critical radius uses a single tangent V85 (89 or
  67 km/h) pooled across sites, not the tangent speed approaching each curve.
- **Mislabelled table.** Table 6 is captioned "V85% for small cars" but holds the large-car
  values.
- **Fit quality only in figures.** The R² values for Eqs. (7) and (8) are in Figures 7 and 8
  and were not read. Each fit has seven points.
- **Unclear check data.** Table 7 is said to be "collected ... in Shandong Province"; whether
  any of it overlaps the fitting data is not stated.
- The data are "available from the corresponding author upon reasonable request".
