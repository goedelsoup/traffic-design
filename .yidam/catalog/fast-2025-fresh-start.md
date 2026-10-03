---
name: Fast et al. 2025 — Urban cycling and the fresh start effect
description: "Winnipeg trail counters (May–September 2014–2019), a corporate bike-parking log, fitness-centre swipes, radar traffic counts on one arterial and coffee sales, compared from Monday to Friday. Commuter-profile trails lose about 22% of their cyclists between Monday and Friday. Read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12180263/fullTextXML
    description: Europe PMC full text (PMC12180263), CC BY, as read
  - kind: url
    value: https://doi.org/10.1186/s12966-025-01785-w
    description: publisher DOI
  - kind: url
    value: https://static-content.springer.com/esm/art%3A10.1186%2Fs12966-025-01785-w/MediaObjects/12966_2025_1785_MOESM1_ESM.docx
    description: Additional file 1 (appendix eFigures 1–5 and R code), as read
---

I. Fast, S. Sobhan, N. Klaprat, T. George, N. Vik, D. Prowse, J. Collett and J. McGavock,
"Urban cycling-specific active transportation behaviour is sensitive to the fresh start
effect: triangulating observational evidence from real world data." *International Journal
of Behavioral Nutrition and Physical Activity* 22 (2025) 81. Authors, title, journal, volume
and article number are from Crossref. The authors are at the University of Manitoba, the City
of Winnipeg's transportation division, a coffee shop and Manitoba Hydro.

**What was read:**
- **Counters** (Methods): "automatic inductive loop detectors embedded in all five trails",
  with "accuracy between 90 and 95%", logged hourly, 2014–2019. Analyses were restricted to
  1 May to 30 September "as cycling rates decline by ~ 90% during winter months in Winnipeg",
  citing another paper (not read).
- **Trail types** (Methods; Results; Fig. 3): trails with "a distinct bi-phasic increase" in
  6:00–9:00 and 15:00–18:00 were classed active-transportation (AT). Three of five were AT;
  two had "a single peak in traffic that occurred in the evening". AT trails had "910 270
  total bicycle counts vs. 313 632" on leisure trails over 2014–2019, and were in denser,
  better connected neighbourhoods (Table 1).
- **Weekly decline** (Results): AT trails "observed a 22% decline cycling traffic by Friday
  compared to Monday (-147 cyclists/day; 95% CI: -199.0 to -94.6 cyclists/day)". Leisure
  trails: "-22.1 cyclists/day; 95% CI: -59.1 to + 15.0". In the commuting windows there were
  "5 fewer cyclists per hour (95% CI: -7.75 to -2.04) on Fridays compared to Mondays".
  The trend was consistent "across all five years ... and across all AT trails".
- **Bike parking** (Results): 56,307 accesses at Manitoba Hydro, 2012–2019, rising from 3640
  in 2012 to 9754 in 2019. Use "declined by ~ 20% (-12 cyclists/day 95% CI: -17 to -7
  cyclists) between Tuesday and Friday", Tuesday being the reference because most staff have
  every other Monday off.
- **Motor traffic** (Results): on "one of the city's busiest roads", May–September 2019 only,
  vehicular traffic "increased 7% (+ 2848 cars/day; 95% CI: +2202 to + 3674 cars/day)" from
  the beginning to the end of the work week.
- **Adjustment** (Statistical analyses): weather and holidays "were included and adjusted
  for in all analyses of daily cycling patterns".
- **Appendix** (Additional file 1, read later): eFigures 1–5 and the R code with its printed
  output. eFigure 3, "Hourly trail counts for all five trails separated for commuting and
  non-commuting windows of time", plots mean counts per hour by weekday and trail. Read by
  eye: in the commuting windows AM falls from about 48 on Monday to about 25 on Friday, NEP
  from about 35 to 17 and YRG from about 33 to 16; TRT from about 21 to 15; HRT stays near
  12. In the non-commuting windows all five stay between about 11 and 25 with no Monday-to-
  Friday fall. eFigure 1 plots "Weekly Bicycle Counts", 2014–2019, all months: AM peaks at
  about 5,000–6,300 a week in summer and every trail sits near zero, a few hundred at most,
  in winter (read by eye). The R code says "first 2 are leisure trails" of "HRT, TRT, AM,
  NEP, YRG". Its first model, fit1, is a linear model of mean hourly count on day of the
  week, trail type, year and commuting window, with no interaction; it prints "DayoftheWeekFriday
  -5.56 1.56 -3.56 5.59e- 4 -8.66 -2.46".
- **Limits** (Discussion): descriptive, no individual-level data, no origin or destination,
  "a medium sized urban setting in a northern climate".

**Defects:**
- The abstract and the Results disagree on the motor-traffic rise: "+ 2248 cars/day; 95% CI:
  2022 to + 3674" in the abstract against "+ 2848 cars/day; 95% CI: +2202 to + 3674" in the
  Results.
- The abstract gives the bike-parking decline as "~ 14%"; the Results give "~ 20%".
- The daily means behind the 22% are not tabulated, so the Monday and Friday volumes must be
  back-calculated.
- Only weekdays in summer are analysed. eFigure 1 shows all months but no weekday split.
- The paper's "5 fewer cyclists per hour (95% CI: -7.75 to -2.04)" is described as restricted
  to commuting windows, but the closest printed model (fit1) pools both trail types and both
  windows, and its interval (-8.66 to -2.46) differs. Which fit gives the paper's figure is
  not shown.
- The motor-traffic comparison is one road in one year, so it cannot show that cyclists
  switched to cars.
