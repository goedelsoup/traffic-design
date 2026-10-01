---
name: Shi et al. 2026 — Overtaking duration on a rural mountainous two-lane highway
description: "Drone trajectories of 93 overtaking manoeuvres (73 complete, 20 censored) on a 300 m straight of a two-lane mountain highway in Yunnan, China; duration and distance by phase, vehicle-type composition, and log-logistic AFT and random-survival-forest models of what shortens the manoeuvre. Read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13533386/fullTextXML
    description: Europe PMC full text (PMC13533386), CC BY, as read
  - kind: url
    value: https://doi.org/10.1371/journal.pone.0357092
    description: publisher DOI
---

C. Shi, S. Fu, Y. Zhao, J. He, P. Ye and W. Yang, "Integrating survival analysis and machine
learning for modeling overtaking duration on rural two-lane highways." *PLOS One* 21(9)
(2026) e0357092. Authors, title, journal, volume, issue and article number are from Crossref.
The authors are employed by a Yunnan road investment company and an engineering consultancy,
as their competing-interests statement declares.

**What was read:**
- **Site** (§2.1): the K81 straight of the Yuan Shuang highway in Yunnan. It is on a 4.8%
  grade, with a design speed of 60 km/h, two 3.75 m lanes and 1.5 m paved shoulders. A drone
  filmed about 300 m of road from 08:00 to 18:00 on four clear days in September 2019.
- **Traffic** (§4.1, Table 2): average daily traffic was 2,984 vehicles. The mix was 58.3%
  passenger cars, 30.6% heavy vehicles and 11.1% motorcycles. The passenger-car 85th
  percentile speed was 73 km/h against a 60 km/h limit.
- **Phases** (§2.3): overtaking runs from crossing the centreline (T1), through occupying
  the opposite lane (T2), to returning (T3).
- **Sample** (§4.1): 93 overtakings, 73 complete and 20 right-censored, "not fully observed
  within the UAV video window".
- **Durations** (Table 3, complete manoeuvres, N = 73): total duration mean 10.2 s (SD 2.4,
  85th percentile 12.5, max 15.6). T1 was 1.7 s, T2 7.2 s and T3 1.3 s. Overtaking distance
  had a mean of 201.2 m (85th 252.0, max 308.4). The final gap to the overtaken vehicle was
  30.5 m. Over all 93: the initial gap was 25.9 m, the overtaking vehicle's initial speed
  68.2 km/h, the overtaken vehicle's 56.9 km/h, and the lateral distance 3.8 m.
- **Who** (Table 4, N = 93): cars made 81.7% of the overtakings, heavy vehicles 18.3% and
  motorcycles none. Heavy vehicles were 44.1% of those overtaken. Oncoming traffic was
  present in 13 cases (14.0%).
- **Models** (Table 7, §4.3): in the log-logistic AFT model, oncoming traffic had exp(β) =
  0.836, a shorter manoeuvre. A heavy vehicle as overtaker had 1.227, a longer one. A higher
  initial speed shortened the manoeuvre (0.984 per km/h). In the SHAP results, the initial
  speed and the speed difference mattered most, with apparent thresholds near 72 km/h and
  10 km/h. The authors say these are "model-based explanatory patterns rather than causal
  effects".
- **Crash context** (Introduction, second hand): overtaking crashes were about a fifth of
  rural two-lane crashes in Iran but about half of the fatalities. In Germany they were 6%
  of 73,916 crashes and about 9% of casualties.

**Defects:**
- Only manoeuvres completed inside a window of about 300 m are fully timed, so the 10.2 s
  mean is biased toward shorter overtakings. The 20 censored ones are excluded from Table 3's
  durations. The longest recorded distance, 308.4 m, exceeds the stated window.
- Table 2 and Table 4 give different vehicle-type shares for the same overtakings. For
  example, cars were 84.2% of overtakers in Table 2 and 81.7% in Table 4.
- In Table 7, the oncoming-traffic interval (0.757–1.131) includes 1 despite p < 0.001. The
  overtaken-vehicle term was kept at p = 0.050 under a p < 0.05 rule. The speed of oncoming
  vehicles and the gap to them are not reported.
- One straight section on one grade, with no crash or conflict data.
