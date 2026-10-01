---
name: Feng et al. 2023 — Lateral spread of left-turning non-motorized vehicles and their conflicts with left-turning cars, two signalized intersections in Guangxi
description: "Drone video of two four-phase signalized intersections in Nanning and Laibin, one with a left-turn waiting area for cars and one without, weekday evening peak: trajectories of left-turning non-motorized vehicles, an 'expansion degree' of their lateral spread, and regression of conflicts with left-turning cars (TTC < 1.6 s) per cycle on flow, riders abreast and spread. Read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10501683/fullTextXML
    description: Europe PMC full text (PMC10501683), CC BY 4.0, as read
  - kind: url
    value: https://doi.org/10.1371/journal.pone.0291504
    description: publisher DOI
---

Tianjun Feng, Jingyao Liu, Chunyan Liang, Xiujuan Tian, Chun Chen and Keke Liu, "Analysis of
left-turn behaviors of non-motorized vehicles and vehicle-bicycle conflicts." *PLOS ONE*
18(9) (2023) e0291504. Authors, title, journal, volume and issue are from Crossref; the
article number is from the full text. The authors are at Jilin Jianzhu University.

**What was read:** the whole article.

## Set-up (§2.2, Table 1)

- "two intersections of Luban Road-Daxuedong Road in Nanning City and Guizhong
  Avenue-Yingbin Road in Laibin City". "Both intersections are typical four-phase
  intersections". Luban Road-Daxuedong Road has a left-turn waiting area;
  Guizhong Avenue-Yingbin Road has none. Table 1 gives the separation of cycles from cars as
  "Marking isolation" and "Physical isolation" respectively, and cycle lengths of 195 and
  200 s.
- "UAV aerial photography obtains the traffic data during weekday evening peak hours of
  17:30–19:30. The intersections are photographed for 3 hours, respectively, and a total of
  102 cycles of samples are obtained." Trajectories by Tracker software at 30.0 fps, with
  manual marking where tracking failed.
- With the waiting area, "When the flow of motor vehicles is large, the left turn waiting area
  is completely occupied by motor vehicles. When the green light starts, the left turn
  non-motor vehicles need to wait for the gap to pass through the left turn waiting area."

## Spread (§3)

- Expansion degree pk = Db/D0, where Db = W/Nb is the lateral width per rider at the widest
  point and D0, the width per rider standing in line, is "generally 0.8m".
- Fit (Eq 7): "pk=0.047Q1-0.012N2+0.134N-0.03T+0.06", R² = 0.852, with Q1 left-turn
  non-motorized flow per cycle, N riders abreast and T left-turn green time.
- Conclusion: "the variation range of the expansion degree of the intersection without a
  left-turn waiting area is 2.10~2.70, and the expansion degree of the intersection with a
  left-turn waiting area is 2.0~2.42."
- Fig 14 text: when the green is short "non-motorized vehicles tend to bypass the vehicle in
  front from the outside due to the cyclists’ eagerness to pass through the intersection".

## Conflicts (§4)

- "This paper collects conflict data between left-turning non-motor vehicles and left-turning
  motor vehicles." "This paper uses 1.6s TTC as the criterion"; "Internationally, 2.0s is
  used".
- Mechanism: "Due to the characteristics of lateral expansion, when motor vehicles in the same
  direction pass through the intersection, some non-motorized vehicles encroach on motor
  vehicles in the same direction."
- Table 7, three example conflicts: car 2.90, 1.30 and 2.50 m/s against rider 4.40, 3.80 and
  5.0 m/s, at 2.5, 4 and 3.0 m.
- Eq 9: "TC=0.162Q1+1.012N+4.210pk-20.003", conflicts per cycle; Table 10 R² 0.936, adjusted
  0.932; Table 11 residual df 46, total 49.
- Validation on 36 further samples (Table 12): flows 85–143 per cycle, observed conflicts 8–20
  per cycle; "the relative error value of the model is 6.3077%".
- "the intersection with left turn waiting area can significantly reduce the conflict between
  non-motor vehicles and motor vehicles." No count or test is given for this.

## Defects

- **Two intersections, one each way.** The waiting-area contrast is one site against another,
  which also differ in city, lane count, separation and timing.
- **The waiting-area claim has no numbers.** §4.1 says "significantly" with no conflict
  counts by site and no test.
- **Sample sizes do not reconcile.** 102 cycles were filmed; the conflict regression has 50
  observations (total df 49), and 36 more are used for validation. Which cycles went where is
  not said.
- **An intercept of −20.** Eq 9 predicts negative conflicts at low flows, so it holds only
  near the observed 85–143 riders per cycle.
- **Eq 7 drops terms.** b1 and b4 are reported as 0.000, and Eq 7 omits them without saying
  whether they were tested.
- **Rider type not separated.** "non-motorized vehicles" are not split into bicycles and
  electric bicycles, though the limitations say research "mainly focuses on bicycles".
- **No validation of TTC.** Conflicts are TTC < 1.6 s, a threshold from "Domestic scholars";
  no link to crashes is shown.
