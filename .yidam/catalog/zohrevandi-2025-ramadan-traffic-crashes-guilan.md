---
name: "Zohrevandi et al. 2025 — Ramadan and daily road traffic crashes in Guilan, Iran"
description: "Daily counts of road traffic crashes, injuries and deaths in Guilan province, Iran, over three years spanning three Ramadans, regressed by Poisson on daily traffic, rainfall, public holidays and a Ramadan indicator."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC11853509
    description: Europe PMC full text (PMC11853509), read in full via the fullTextXML endpoint
  - kind: url
    value: https://doi.org/10.1186/s12889-025-21980-5
    description: publisher DOI
---

B. Zohrevandi, E. Homaie Rad, N. Sayad Normohamadi, S. Shahnazari, B. Monsef-Kasmaei and
N. Khodadadi-Hassankiadeh, "Does fasting in Ramadan increase the risk of traffic accidents?
A time series analysis." *BMC Public Health* 25 (2025) 765, published 24 February 2025.
Authors, title, journal, volume, article number and date are from Crossref. The licence is
CC BY-NC-ND 4.0.

## What was read

The whole article: abstract, Introduction, Methods, Results, Tables 1–5, Discussion,
Limitation and Conclusion.

- **Data, Methods.** Daily counts of crashes "leading to car damage, injury and death of the
  occupants or pedestrians" in Guilan province, from the Iran Road Maintenance and
  Transportation Organization, with daily traffic from "the online cameras" on "one road" and
  daily rainfall.
- **Model, Methods.** Y = β0 + β1·traffic + β2·rainfall + β3·holiday + β4·Ramadan, with a
  "Poisson estimator", for daily crashes, injuries and deaths.
- **Means, Table 1.** Daily crashes 42.16 (SD 17.72) in Ramadan and 40.26 (17.19) in other
  months; injuries 30.61 and 26.77; deaths 1.51 and 1.82.
- **Table 2.** Daily crashes 27.24 against 24.77 (p 0.040); injuries 18.31 against 15.40
  (p 0.001); deaths 0.96 against 0.89 (p 0.67). Traffic 19,690.28 cars in Ramadan against
  21,096.69 in other months (p 0.002). Speed 76.08 against 74.56 km/h (p 0.09).
- **Table 3, crashes.** IRR for Ramadan 1.141 (1.098–1.185); holiday 1.136 (1.106–1.166);
  rainfall 1.004 per mm.
- **Table 4, injuries.** Ramadan 1.190 (1.136–1.246); holiday 1.101 (1.065–1.138).
- **Table 5, deaths.** Ramadan 1.133 (0.932–1.377, p 0.210); holiday 1.234 (1.078–1.412).
- **Limitation.** Nothing was known about fasting, blood sugar or sleep in those who crashed.

## Defects noticed

- **Traffic volume is reported both ways.** The abstract says "The amount of traffic
  increased significantly" and the Conclusion repeats it, but Table 2 has fewer cars in
  Ramadan (19,690) than in other months (21,097).
- **Two sets of daily means.** Table 1 gives about 40 crashes a day, Table 2 about 25; the
  text calls the second "during the daytime" without defining it.
- **Study period stated three ways:** "March 21, 2013 to 2016", "between April 2014 and April
  2017", and 2013–2016 in the table titles.
- **Count model.** A plain Poisson model on daily series, with no term for overdispersion,
  autocorrelation, day of week or season, will understate standard errors. That is the
  reader's reading of the Methods; three Ramadans carry the contrast.
- **Traffic from one road** stands for the province's exposure.
- **Fasting is not measured.** The exposure is the calendar month, so fasting, changed trip
  timing and holiday travel are not separated.
- Table 2's "Lowest" for traffic in other months is 208332.91, above its "Highest", and Table
  5's SD for traffic reads "-06E6.74": typesetting errors.
