---
name: "Orvin, Bachhal and Fatmi 2021 — modelling shared e-scooter demand in Kelowna"
description: "22,720 shared e-scooter trip origins in Kelowna, Canada, from 13 July to 25 October 2019, counted by census dissemination area and six time-of-day periods: 34% of trips at mid-day and 36% in the afternoon against 4% in the morning, about 70% in July and August, 91% from downtown and urban-centre areas, and a zero-inflated negative binomial model of the counts."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC13038140
    description: full text, Europe PMC (PMC13038140), CC BY 4.0
  - kind: url
    value: https://doi.org/10.1177/03611981211051620
    description: DOI
---

M. M. Orvin, J. K. Bachhal and M. R. Fatmi, "Modeling the Demand for Shared E-Scooter
Services." *Transportation Research Record* 2676(3) (2022) 429–442, published online 21
October 2021. Bibliographic details from Crossref. Licence CC BY 4.0.

## What was read

The whole article through Europe PMC's full-text XML: introduction, data, methodology,
Tables 1–3, results and conclusions. Figures 1–2 and the validation table were not read
beyond what the text reports.

- **Data, Sources of Data.** Trip counts come from the city's "shared mobility manager
  database" via the Populus platform, at the dissemination-area level: "There are a total of
  167 DAs in Kelowna." Periods: "early morning (3:00–6:00 a.m.), morning (6:00–10:00 a.m.),
  mid-day (10:00 a.m.–3:00 p.m.), afternoon (3:00–7:00 p.m.), evening (7:00–10.00 p.m.), and
  night (10.00 p.m.–6:00 a.m.)". "This dataset does not include information on the
  availability of e-scooters in the DAs."
- **Season and volume, Overview.** "SES started in Kelowna on July 13, 2019 and most of the
  operators were not active in the winter season." "During this period, a total of 22,720 SES
  trips originated in Kelowna." "E-scooters are removed from the streets at night,
  rebalanced, recharged, and returned within the city-authorized e-scooter network the next
  morning."
- **Week, Overview.** "The percentage share of total weekday and weekend trips per day was
  found to be 42% and 58%, respectively." "Approximately 70% of trips were counted during the
  months of July and August".
- **Day, Overview.** "higher demand is observed during mid-day (i.e., around 34% of total
  trips) and afternoon (i.e., around 36% of total trips)." "demand was higher during the
  evening (i.e., 20% of total trips) compared with the morning (i.e., 4% of total trips) and
  night time (i.e., 5% of total trips)."
- **Space, Overview.** "around 91% of the total trips originate from DAs in the downtown and
  urban city center." "Out of the 167 DAs in Kelowna, 114 DAs are found to have zero count at
  all times."
- **Model, Table 3.** Count component: summer 0.88; mid-day × weekend 0.44; afternoon ×
  weekday 0.36; rain −0.26; density of cycle track 0.78; mean elevation −0.35; average age
  −0.15. Zero component: evening × weekday −0.51.
- **Interpretation, Results.** Users "might use SES for recreational purposes during the
  mid-day of weekends and for commuting purposes during the afternoon peak hour of weekdays."
- **Limitations, Conclusions.** "the demand model is developed based on a small sample of
  data from Kelowna, British Columbia." The model's transfer to other cities is untested.

## Defects noticed

- **Supply is not controlled.** The authors say origins are "dominated by the availability of
  e-scooters" yet the data hold no availability, so the spatial and time-of-day pattern is
  partly where and when operators put scooters out.
- **Overlapping periods.** Night (10 p.m.–6 a.m.) contains early morning (3–6 a.m.), so the
  period shares cannot be cleanly read; the five quoted shares sum to 99%.
- **Ambiguous weekend share.** "42% and 58%" "per day" does not say whether it is the share
  of all trips or of the average day.
- **Commuting reading against its own data.** A weekday afternoon effect is read as
  commuting, while morning trips are 4% of the total.
- **One partial season.** Fifteen weeks from the launch in one small city; novelty use in the
  first summer cannot be separated from a settled pattern.
