---
name: "Čulík et al. 2025 — Converting a single-lane roundabout to a turbo roundabout"
description: "A congested five-arm single-lane roundabout in Pezinok, Slovakia, counted on video for 12 hours, assessed by the Slovak capacity method and by a calibrated Aimsun microsimulation against a proposed turbo-roundabout conversion; the conversion cuts simulated delay on every arm, the capacity method shows one arm getting worse, and a generic four-arm turbo roundabout at 3500 PCU/h works only when most traffic runs on the main direction."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12656041/fullTextXML
    description: full text XML from Europe PMC, read in full including Tables 3–11; CC BY 4.0
  - kind: url
    value: https://doi.org/10.3390/s25227002
    description: publisher DOI
---

K. Čulík, A. Kalašová, P. Fabian and J. Ondruš, "Enhancing Intersection Efficiency: A
Comparative Analysis of Converting Single-Lane Roundabout to Turbo Roundabout." *Sensors*
25(22), 7002, 2025. PMC12656041. Authors, title, journal, volume, issue and DOI are from
Crossref; the article number is from the PMC record. Licence CC BY 4.0.

## What was read

The whole article, from the Europe PMC full-text XML, including Tables 3–11. Figures 16–19
are images and were not read; their numbers are taken only where the text states them.

- §2.1: the survey was on Thursday 26 October 2023, 6:00–18:00, on video. It counted 27,466
  vehicles, "including 58 cyclists, 106 motorcyclists, 24,269 passenger cars, 2482 light
  trucks, 349 heavy trucks, and 202 buses". The morning peak hour, 7:30–8:30, had 2550
  vehicles; the afternoon peak hour, 15:45–16:45, had 2586.
- §3.1: "The original small roundabout had 5 arms with an outer diameter of 43 m and a single
  lane on the circular roadway with a width of 6 m."
- §3.2: the proposal is the basic turbo form, doubling entry and exit lanes on arms 2 and 5.
  Arm 3, which serves adjacent businesses, is moved outside the roundabout.
- Table 4: queues observed on the survey and simulated agree within 6% on arms 1, 2 and 4.
- Table 6: capacity-method waiting time for the single-lane roundabout. In the 2023 morning
  peak it is 22.1, 63.6, 17.7, 119.3 and 206.8 s on arms 1–5, LOS C, E, B, F and F.
- Table 7: capacity-method waiting time for the proposed turbo roundabout. The worst lane is
  arm 4: 32.1 s (LOS D) in the 2023 morning peak and 53.6 s (LOS E) in the 2023 afternoon
  peak.
- Tables 8–9: simulated delay, 64 replications. In the morning peak, the single-lane
  roundabout gives 30.79, 18.92, 273.95 and 218.40 s on arms 1, 2, 4 and 5; the turbo
  roundabout gives 7.02, 2.55, 17.65 and 2.76 s. In the afternoon peak the figures are 72.96,
  57.13, 90.59 and 51.06 s against 12.63, 4.54, 15.82 and 2.45 s.
- §3.5, on H1: by the capacity method, "AP: Arm 4: 33.4 s → 53.6 s (60.5% increase)". The
  authors write: "It is not possible to definitively confirm or refute Hypothesis H1".
- §4: a generic four-arm turbo roundabout was run at 3500 PCU/h under five splits of traffic
  between the main direction and the rest. By the capacity method, "the intersection can manage
  3500 PCU/h with an acceptable waiting time only in scenario S70". By simulation it "can
  indeed handle a load of 3500 PCU/h in scenarios S70 and S60, with a delay time below 60 s".
  Loads up to 2500 PCU/h give waiting times "below 10 s … regardless of traffic distribution".
- §4 limits: "the human factor was not considered", and "traffic safety was not assessed".
  Cyclists (2 per hour) and pedestrians (14 per hour) "were neglected in the simulation"
  (§3.4).
- §5: "the threshold capacity of a TR is 3200 PCU/h, at which the roundabout in its standard
  configuration can handle the load under any traffic flow distribution".

## Defects noticed

- The turbo roundabout was not built. Every result for it is a calculation or a simulation,
  calibrated on the single-lane roundabout as it runs today.
- The two methods disagree by large margins on the same layout and the same hour. For the
  single-lane roundabout's arm 2 in the morning peak, the capacity method gives 63.6 s and the
  simulation 18.92 s. For the turbo roundabout's arm 4 in the afternoon peak, they give 53.6 s
  and 15.82 s. The paper reads the gap as the simulation being "more positive" (H2), not as an
  open question about which is right.
- §3.4 says the single-lane roundabout's delay on "arms 4 and 5 … exceeds 3 and 4 min,
  respectively". Table 8 gives 273.95 s on arm 4 and 218.40 s on arm 5, which is the other
  way round.
- §3.4 says that in the afternoon peak "significant delays were no longer observed". Table 9
  gives 72.96 s and 90.59 s on arms 1 and 4.
- Table 4 is captioned "Comparison of the results of the capacity assessment and the
  microsimulation", but its columns compare the survey with the simulation.
- Table 11 gives the afternoon total as "24,319.7"; the text gives 2432.
- §5 gives a threshold of 3200 PCU/h for any distribution, and full capacity above 3600 PCU/h.
  §4 gives 2500 and 3500 PCU/h, and the 3200 figure is not derived in the text; it may come
  from Figure 18, which was not read.
- A second, already built, turbo roundabout was surveyed and simulated (Tables 10–11), but its
  location is not given, and observed delays there are not reported beside the simulated ones.
- Safety, driver lane errors, and pedestrian and cyclist effects are all outside the analysis,
  though the abstract weighs "conflict points and weaving behavior" qualitatively.
