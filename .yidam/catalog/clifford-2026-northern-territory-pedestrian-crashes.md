---
name: "Clifford et al. 2026 — Pedestrian crashes in the Northern Territory, Australia, 2013–2023"
description: "Police crash records (709 pedestrian crashes, 84 deaths) and hospital admissions for the Northern Territory, 2013–2023: population rate ratios by sex, age and Aboriginal and Torres Strait Islander status, and logistic regressions of fatal and severe outcomes on light condition, speed limit, road geometry and alcohol and drug involvement."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC13154718
    description: Europe PMC full text (PMC13154718), read in full via the fullTextXML endpoint
  - kind: url
    value: https://doi.org/10.1002/hpja.70191
    description: publisher DOI
---

S. Clifford, K. K. S. Lee, G. Lamba, A. Dadi, R. Canty, F. Wardle, R. Ramsamy and C. J. C.
Wright, "Pedestrian Crashes in the Northern Territory, Australia: A Detailed Epidemiological
Analysis From 2013 to 2023." *Health Promotion Journal of Australia* 37(3) (2026) e70191.
Authors, title, journal, volume, issue and article number are from Crossref. The licence is
CC BY-NC 4.0, per Crossref and the full text.

## What was read

The whole article: abstract, §1–6 and Tables 1–6. Figures 1–3 (quarterly rate series) were
seen only as captions; supplementary Tables S1–S2 were not read.

- **Data, §2.3.** Police records coded "Hit Pedestrian", 1 January 2013 to 30 June 2023, from
  the NT Vehicle Accident Database; hospital admissions with pedestrian-injury ICD-10 codes,
  2013 to June 2022.
- **Counts, §3.** "709 pedestrian crashes recorded by police, involving 727 pedestrians and
  723 drivers"; 82 fatal crashes and 84 deaths; 1154 hospital admissions.
- **Light, Table 3.** Crashes / fatalities: daylight 286 / 8; dawn or dusk 29 / 6; "Dark—with
  street lights" 289 / 31; "Dark—no street lights" 103 / 37.
- **Speed limit, Table 3.** Fatalities: 26 at 70–90 km/h and 26 at 100+ km/h. §3.3: "the
  majority of fatalities (64%) occurred on roads with a speed limit of 70 km/h and over".
- **Regression, Table 6.** Odds ratios against daylight, for a fatal outcome: dawn/dusk 10.90
  (1.66–71.37); dark with street lights 1.17 (0.34–3.97, p 0.806); dark without street lights
  10.99 (2.95–40.94). For a severe outcome (fatal or admitted): 2.05 (0.81–5.16), 1.58
  (1.06–2.36) and 2.68 (1.41–5.11). Speed limit, per km/h: 1.03 (1.01–1.05) fatal, 1.02
  (1.01–1.03) severe. Alcohol-related: 65.38 (23.79–179.68) fatal, 3.34 (1.55–7.19) severe.
  Drug-related: 13.20 (3.12–55.80) fatal. Rural location, traffic density, road geometry and
  speeding were not significant.
- **Speeding, Table 4 and §4.** 14 crashes (2%) and 5 fatalities (6%) were recorded as
  speeding-related; the authors read the speed-limit effect as "not a result of speeding but
  of high‐speed limits."
- **Alcohol, Table 4.** 62 of 82 fatalities (76%) and 98 of 709 crashes (14%) were recorded
  as alcohol-related; "These data do not differentiate between the alcohol use of drivers or
  pedestrians." Table 5: driver BAC unknown for 509 of 723 (70%).
- **Conclusion, abstract.** "Improving lighting on roads with speed limits ≥ 70 km/h should be
  prioritised, or speed limits reduced where lighting upgrades are not feasible."

## Defects noticed

- **Odds ratios read as percentages.** §3.5 calls the dawn/dusk odds ratio of 10.90 "a 10.9%
  increase in odds" and the lit-darkness ratio of 1.58 "a 1.6% increase"; §4 calls an odds
  ratio of 1.03 per km/h an increase "by 3.3%". The ratios themselves are in Table 6.
- **Confidence intervals transposed.** §3.5 gives the unlit-darkness fatal ratio with the
  dawn/dusk interval (1.66–71.37) rather than its own (2.95–40.94), and §4 gives the alcohol
  severe-injury ratio with the drug interval (3.12–55.80) rather than 1.55–7.19.
- **Rural row in Table 3 does not add up.** The fatality column gives 31 rural "62%" and 51
  non-rural "38%"; 31 of 82 is 38%. With 82% of crashes coded rural while 60% of the
  population lives in Greater Darwin (§1), the labels may be swapped. This is the reader's
  reading.
- **Lighting is not exposure-adjusted.** There is no count of pedestrians walking in each
  light condition, so the odds ratios compare outcomes given a crash, not crash risk.
- **Alcohol attribution is party-blind** and BAC is missing for most drivers (Table 5).
- **Small cells.** Six dawn/dusk fatalities underlie an odds ratio of 10.90, hence the wide
  interval.
