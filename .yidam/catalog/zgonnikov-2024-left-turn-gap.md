---
name: Zgonnikov 2024 — Left-turn gap acceptance in a driving simulator, with a drift-diffusion model
description: "Simulator study of 16 drivers making 1,878 far-side turns (left, in right-hand traffic) across one oncoming car at 4–6 s and 90–150 m, with a drift-diffusion model of the go/stay decision fitted to each driver. Read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10958748/fullTextXML
    description: Europe PMC full text (PMC10958748), CC BY 4.0, as read
  - kind: url
    value: https://doi.org/10.1177/00187208221144561
    description: publisher DOI
---

A. Zgonnikov, D. Abbink and G. Markkula, "Should I Stay or Should I Go? Cognitive Modeling of
Left-Turn Gap Acceptance Decisions in Human Drivers." *Human Factors* 66(5) (2024) 1399–1413,
online 19 December 2022. Authors, title, journal, volume, issue, pages and dates are from
Crossref.

**What was read:**
- **Participants and setup** (Method): "Sixteen participants (mean age 27 (range: 22 to 34)
  years old; 10 male, 6 female)", licensed 8 years on average. Fixed-base simulator, 65-inch
  screen, Logitech G29 wheel, CARLA software, right-hand traffic.
- **Protocol**: drivers stopped fully at a stop line marked by a stop sign; "at the moment the
  driver stopped, an oncoming vehicle instantaneously appeared across the intersection at a
  distance of 90, 120, or 150 m", with initial time-to-arrival (TTA) 4, 5 or 6 s, and held
  constant speed (Table 1: 15 to 37.5 m/s). 120 left turns per driver; 1,878 analysed.
- **Results**: drivers went first in 47% of turns. "probability of a decision to go increased
  with initial time-to-arrival (z = 9.1, p < 0.001) and initial distance (z = 9.4, p <
  0.001)" (Table 2: estimates 1 and 1.4). Response time of "go" decisions "increased with
  initial time-to-arrival (t = 4.7, p < 0.001), but there was no evidence that it was affected
  by initial distance (t = −1.4, p = 0.16)" (Table 3). At 4 s and 90 m there were "only 11
  response times across 16 participants".
- **Model** (Equations 1–4): evidence accumulates at a rate α((TTA + βd) − θcrit) plus noise,
  until it reaches a boundary that shrinks as TTA falls; a normally distributed non-decision
  time is added. Eight free parameters, fitted per driver. In hold-one-condition-out
  cross-validation the predictions "still matched" the group data, "albeit less well";
  the worst condition was 4 s at 150 m (37.5 m/s).
- **Limitations** (Discussion): no response time for "stay" decisions; up to 15% of "go"
  trials may include a change of mind; the model does not cover the acceleration after a
  decision.

**Defects noticed:**
- Sixteen young drivers in a fixed-base simulator. Each faced one oncoming car that appeared
  suddenly while they were stopped; real gaps arrive in a stream that drivers can watch.
- The coding of the condition variables in Tables 2 and 3 is not stated, so the estimates
  cannot be turned into odds per second or per metre. The RT intercept of −0.63 suggests a
  transformed or centred scale that the text does not give.
- The go probability for each condition appears only in Figure 5, which was not read as
  numbers. The fitted parameter values are in the OSF material (osf.io/x3ns6), not read.
