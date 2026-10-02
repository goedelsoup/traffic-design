---
name: "Wall et al. 2016 — The Effect of Sharrows, Painted Bicycle Lanes and Physically Protected Paths on the Severity of Bicycle Injuries Caused by Motor Vehicles"
description: "Safety (Basel) 2(4):26; 839 cyclists struck by motor vehicles and treated at one Manhattan Level-1 trauma centre, 2008–2014, with crash sites geocoded to the city's bicycle route map; monthly injury counts modelled before and after route installation, and injury severity by route type; read in full from the author manuscript in Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5858726/fullTextXML
    description: Europe PMC full-text XML of the NIH author manuscript (NIHMS926676), CC BY 4.0, as read
  - kind: identifier
    value: doi:10.3390/safety2040026
    description: publisher DOI
---

S. P. Wall, D. C. Lee, S. G. Frangos, M. Sethi, J. H. Heyer, P. Ayoung-Chee and C. J. DiMaggio,
"The Effect of Sharrows, Painted Bicycle Lanes and Physically Protected Paths on the Severity of
Bicycle Injuries Caused by Motor Vehicles." *Safety* 2(4), article 26, published 10 December
2016. Authors, title, journal, volume, issue, article number and date are from Crossref. The
text read is the author manuscript; the XML has no page breaks, so locations are by section
and table.

## What was read

The whole article, including Tables 1–3.

- **Sample (§2.1, §3).** Cyclists "presenting to Bellevue Hospital, an urban Level-1 trauma
  center in NYC", from two prospective studies, December 2008 to June 2011 and February 2012 to
  August 2014; 842 struck by motor vehicles, 839 analysed. "Of the 839 patients, 698 (83%) had
  no or mild (ISS 0–8), 90 (10%) had moderate (ISS 9–15), 24 (2.9%) had severe (ISS 16–25), and
  27 (3.2%) had critical (>25) injuries; five patients died."
- **Route assignment (§2.2).** Crash addresses from ambulance records were geocoded to the city
  transportation department's bicycle route shapefile, with installation dates, so a crash
  counts as on a route only if the route existed then.
- **Injury-count model (§2.3).** Quasi-Poisson on monthly counts with terms for route, period
  and their interaction and "log ( pedestrian count )" as offset. "Sharrows and painted
  bicycle lanes were merged into a composite category due to low numbers of incidents
  occurring nearby Sharrows." The authors define β1 as "the effect when path or lane is set to
  1 and the time period is set to zero", and the interaction as "a measure of the change in
  incidence density ratios from the pre-intervention period to the post-intervention period".
- **Injury-count results (§3.1).** "Painted bicycle lanes were associated with almost 90%
  fewer injuries (IDR = 0.09 95% CI 0.02–0.33)." Protected paths: "(IDR) = 0.76, 95% CI
  0.00–20.61". "The interaction term for painted bicycle lanes indicated a non-statistically
  significant increase in injuries of 30% (IDR = 1.3 95% CI 0.9–1.8)." For protected paths
  the interaction was "IDR = 0.22, 95% CI 0.01–492".
- **Table 1, by route.** ISS 0–8 against ISS >8: none 486 and 78; sharrow 38 and 13; painted
  bicycle lane 91 and 22; physically protected path 58 and 17.
- **Table 3, severity (ISS >8), adjusted odds ratios.** Sharrow 1.94 (p 0.086, 0.91–4.15);
  painted bicycle lane 1.52 (p 0.159, 0.85–2.71); physically protected path 1.66 (p 0.136,
  0.85–3.22). Unadjusted, sharrow 2.02 (p 0.040), painted lane 1.50 (p 0.130), protected path
  1.79 (p 0.052). Delivery worker 0.35, age 18–55 0.48.
- **Conclusions (§5).** "sharrows, painted bicycle lanes, and physically protected paths were
  associated with fewer injuries, but when injuries occur, they tended to be more severe."
- **Limitations (§4).** "it may be that the bicyclist was on a street with an available
  painted bicycle lane or physically protected path, but the individual was not actually
  riding in it." "That there are bicycling injuries in bicycle paths and lanes is a tautology.
  That is where the bicyclists are." Pedestrian counts stood in for cycling: crash cross
  streets matched count locations "in 61.9% of the data".

## Defects noticed

- **The 90% is not a lane effect.** By the authors' own definition, β1 (IDR 0.09) is the
  difference between route and non-route segments in the period before the route existed
  (§2.3). The change after installation is the interaction term, which for painted lanes was a
  non-significant 30% increase (IDR 1.3, 0.9–1.8). The abstract and conclusions present the
  0.09 as "Painted bicycle lanes reduced injury risk by nearly 90%".
- **Painted lanes include sharrows** in the injury-count model (§2.3), though the severity
  model separates them.
- **No severity result is significant after adjustment** (Table 3), yet the conclusions say
  injuries "tended to be more severe" on all three route types.
- **Exposure by proxy.** Pedestrian counts stand in for cycling volume (§4); a route that
  draws more riders will show more injuries per pedestrian.
- **One trauma centre.** Severe cases are over-represented, and higher-severity clusters sit
  at the edge of its catchment (§4).
- **Table 1 does not sum to 839.** Its route rows total 803, with 130 rather than 141 cases of
  ISS >8; the gap is presumably missing data, which the tables do not show.
- **The abstract names another model.** It says "We used negative binomial modeling"; the
  methods fit "over-dispersed quasi-Poisson models" (§2.3).
- **Protected-path intervals are uninformative.** 0.00–20.61 and 0.01–492 (§3.1).
