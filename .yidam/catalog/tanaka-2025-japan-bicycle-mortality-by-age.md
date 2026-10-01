---
name: "Tanaka et al. 2025 — Bicycle-related casualties and deaths by age in Japan"
description: "Japanese police casualty counts (2010–2020) and vital-statistics deaths (1995–2020) for cyclists by ten-year age group: riders aged 80 and over were the least often recorded as casualties per head of population, but the most likely to die once a casualty, about fifteen times the rate at 40–49; deaths per casualty showed no decline over the decade."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11941933/fullTextXML
    description: full text XML from Europe PMC, read in full including Tables 1, 3 and 5; CC BY 4.0
  - kind: url
    value: https://doi.org/10.3390/ijerph22030322
    description: publisher DOI
---

S. Tanaka, K. Shimizu and S. Gilmour, "Trends in and Risk Factors for Bicycle-Related
Mortality in an Ageing Cycling-Centric Country: Analysis of Japanese Administrative Data."
*International Journal of Environmental Research and Public Health* 22(3), 322, 2025.
PMC11941933. Authors, title, journal, volume, issue, article number and DOI are from Crossref.
Licence CC BY 4.0.

## What was read

The whole article, from the Europe PMC full-text XML, including Tables 1, 3, 5 and 7. The
supplementary Tables S1–S3 and Figures S1–S3 were not obtained.

- §2.1: casualties are from the National Police Agency's annual reports, 2010–2020. Deaths are
  from vital statistics, "Codes v10-19 for pedal cycle riders injured in transport accidents
  between 1995 and 2020".
- §2.2: Poisson regression with ages 40–49 as reference. "Casualty rates were analysed by
  population." Mortality was analysed against two denominators, population and casualties.
- Table 1 (casualties per population, 2010–2020, N = 1,163,017): IRR 3.77 at ages 10–19, 1.19
  at 70–79 and 0.64 at 80+.
- §3.2.1, mortality per population: "The IRR sharply increased to 12.62 [95% CI, 11.35–14.04]
  in men ages 70–79 and 28.15 [25.29–31.35] in ages 80 and over." For women, 10.67 at 70–79
  and 4.00 at 80+.
- Table 5 (deaths per casualty, 2010–2020, 8254 deaths): IRR 0.39 at 0–9, 6.63 at 70–79 and
  15.18 [12.72–18.11] at 80+. Deaths at 70–79 and 80+ were 2379 and 2164. The year term was
  0.98 (p = 0.21).
- §3.2.2: "Deaths per casualty did not show significant annual trends except for age nine and
  under with an upward trend."
- §3.2.3, trauma registry 2004–2018: head injuries were 54.06% of bicycle injuries against
  26.23% for car occupants.
- §4.1: "statistics on exposure data of bicycle injuries are not reported specifically for
  this age group".
- §4.3: "no covariates other than age and gender were used for adjustment".

## Defects noticed

- No exposure. Every rate is per head of population or per casualty, never per distance or
  trip. A low casualty rate at 80+ may reflect less cycling, not safer cycling, and the paper
  cannot tell them apart.
- Deaths per casualty divides a vital-statistics count by a police count. The two registries
  differ in coverage. ICD codes V10–V19 include non-traffic cycling deaths, and police
  casualty reporting is incomplete for minor injuries. Neither gap is discussed.
- The abstract says "people over 70 years old" face "more than 10 times the risk … (IRR =
  12.62)". In the results that figure is for men aged 70–79 only; women aged 80+ were at 4.00.
- §3.1 calls the 30–39 IRR of 0.99 "nearly a quarter" of the 10–19 rate. Its interval in
  Table 1, 0.79–1.00, is lopsided about the estimate.
- §3.2.1 gives an annual percent change as "IRR = −8.61". The men-in-their-20s interval,
  "−1.07% [−3.16 to −0.97]", does not contain its own estimate.
- The trauma-registry comparison with cars and motorcycles is of registered patients, not of
  crashes, and is not adjusted for age.
