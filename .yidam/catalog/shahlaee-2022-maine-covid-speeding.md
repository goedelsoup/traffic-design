---
name: "Shahlaee et al. 2022 — Speeding on rural Maine roads during and after the COVID-19 stay-at-home order"
description: "Mixed-effect binomial models of 5-minute loop-detector counts at 23 rural count stations in Maine, February, April and May of 2019, 2020 and 2021, giving the odds of driving 10, 15, 20 or 25 mph over the limit during the April–May 2020 stay-at-home order and a year later, with 5-minute traffic count in the model; read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9444491/fullTextXML
    description: Europe PMC full text (PMC9444491), Elsevier COVID-19 collection re-use grant, as read
  - kind: url
    value: https://doi.org/10.1016/j.aap.2022.106828
    description: publisher DOI
---

A. Shahlaee, M. Shirazi, E. Marshall and J. N. Ivan, "Modeling the impact of the COVID-19
pandemic on speeding at rural roadway facilities in Maine using short-term speed and traffic
count data." *Accident Analysis & Prevention* 177 (2022) 106828. Authors, title, journal,
volume, article number and year are from Crossref.

**What was read:** the whole article as Europe PMC full text: abstract, §1–§3 (data
description, Table 1 variables, Table 2 mean 5-minute counts, Table 3 speed distributions at
three 55 mph stations), §4 (model, Eq. 1–2), §5 with Tables 4–6 (coefficients and odds ratios
for rural major collectors, minor arterials and non-Interstate principal arterials), and §6.

- Data: 10 stations on rural major collectors, 6 on rural minor arterials and 7 on rural
  non-Interstate principal arterials, each with loop detectors in both directions; the first
  28 days of February, April and May in 2019, 2020 and 2021 (§3). Records affected by
  construction zones and other interrupted flow were removed.
- Model: per 5-minute interval, the count of vehicles exceeding the limit by 10, 15, 20 or
  25 mph out of all vehicles counted, modelled as binomial with a logit link and a random
  intercept per station (Eq. 2). Covariates: ln(5-minute count), weekend, morning and evening
  peak, April, May, speed-limit dummies, a stay-at-home dummy (April and May 2020) and a
  post dummy (April and May 2021). References are off-peak, weekday, February and a limit of
  45 mph or less (§3).
- Stay-at-home odds ratios for 10/15/20/25 mph over: major collectors 1.267/1.343/1.540/1.664;
  minor arterials 1.333/1.316/1.487/1.493; principal arterials 1.385/1.514/1.653/1.823
  (Tables 4–6). Post (2021) odds ratios: major collectors 1.212/1.267/1.429/1.581; minor
  arterials not significant/0.970/1.087/1.222; principal arterials 1.072/1.174/1.251/1.364.
  These reproduce from the printed coefficients to within rounding.
- ln(count) odds ratios, 10/15/20/25 mph: major collectors 0.954/0.960/0.619/0.606; minor
  arterials 0.769/0.620/0.427/0.410; principal arterials 0.879/0.771/0.653/0.503.
- Table 2: mean 5-minute counts fell in April 2020, e.g. minor arterials, morning peak,
  15.6 (2019) to 9.6 (2020). Table 3: at one 55 mph major-collector station, vehicles over
  60 mph in the April morning peak went from 41.17% (2019) to 59.72% (2020) and 58.98%
  (2021).
- The authors attribute the residual increase to "reduction in speeding enforcement or change
  in perceived risk" (§6) and describe the enforcement reduction as "anecdotal evidence"
  (abstract, §1).

**Defects noticed:**

- The abstract and §6 compare the order period "to the same months in 2019", but the
  reference category for both dummies is every observation not flagged, net of month
  effects: February 2019, 2020 and 2021 and April–May 2019. February 2021 falls after the
  order yet sits in the reference, and there is no year term, so a general 2019→2021 shift
  in February would be absorbed differently from one in spring.
- Enforcement and perceived risk were not measured; the attribution of the residual effect
  to either is the authors' conjecture.
- The binomial treats every vehicle in an interval as independent and has no term for
  overdispersion or serial correlation within a station, so the very small standard errors
  (e.g. 0.003 on the stay-at-home coefficient) are probably too small.
- Vehicle class and number of lanes per station are not given; the facility types are
  functional classes, not cross-sections.
- Minor typographical faults: §5.1 lists thresholds as "10, 20, 20, and 25 mph"; §5.3 says
  odds of speeding fall "as the natural log of traffic count decreases", which inverts the
  sign in Table 6; the Table 3 lead-in names "minor collectors" for minor arterials. The
  minor-arterial 55 mph odds ratio at +25 mph (2.204) has the opposite sign from every other
  speed-limit coefficient and is not discussed.
