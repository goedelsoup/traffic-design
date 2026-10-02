---
name: "Jiang, Hu, Zhang, Gao, Jia, Wu, Wang & Yang (2014) — Traffic Experiment Reveals the Nature of Car-Following"
description: "A 25-car platoon driven without overtaking behind a leader held at constant speeds of 7–50 km/h on a 3.2 km open suburban road in Hefei, China, tracked by GPS every 0.1 s; the standard deviation of each car's speed grows along the platoon, linearly at low speed and concavely at higher speed, unlike four classical car-following models."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: identifier
    value: doi:10.1371/journal.pone.0094351
    description: publisher DOI
  - kind: identifier
    value: pmc:PMC3989229
    description: full text read via Europe PMC fullTextXML (CC BY 4.0)
  - kind: url
    value: https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0094351.g004
    description: Figure 4 image, read for approximate values
---

Jiang R., Hu M.-B., Zhang H. M., Gao Z.-Y., Jia B., Wu Q.-S., Wang B., Yang M. (2014).
Traffic Experiment Reveals the Nature of Car-Following. *PLoS ONE* 9(4), e94351.
doi:10.1371/journal.pone.0094351. Bibliographic details from Crossref.

## What was read

The full text, and Figure 4 as an image.

- **Set-up (Methods).** "The experiment was carried out on January 19, 2013 on a 3.2 km
  stretch of the Chuangxin Avenue in a suburban area in Hefei City, China. There are no
  traffic lights on the road section." The platoon was 25 passenger cars. GPS recorded
  "locations and velocities every 0.1 second", with errors "within ± 1 m for location and
  within ± 1 km/h for velocity". "Other drivers in the experiment are required to drive their
  cars as they normally do, but overtaking is not allowed."
- **The leader.** It held "pre-determined constant values". It had cruise control from
  45 km/h, so "the fluctuation of the leading car is very small when its velocity is set at a
  value greater than or equal to 45 km/h". Two runs went at 15 km/h, then about 7 km/h with
  no accelerator, then 20 km/h. "for safety reason, the actual velocity of a car is lower
  than that shown by the speedometer".
- **Scope.** "we only analyze the experiment data in which the speed of the leading car is
  below or equal to 50 km/h". Two sets of runs used different car orders (Table 1).
- **Spacing is not fixed by speed (Results).** For the second car at nearly constant
  25 km/h, "the spacing fluctuates slightly around 15 m" and then "has increased to more than
  30 m, even though the traveling speed of that car remains nearly constant". At about
  41 km/h "the spacing also changes significantly between 15 m and 40 m".
- **Growth along the platoon.** In Figures 3A–3D "the velocity fluctuation amplitude of the
  cars in the rear part of the platoon has exceeded 20 km/h". At a leader speed of about
  15 km/h "some cars in the rear part of the platoon have occasionally completely stopped",
  and at about 7 km/h they "will have to completely stop from time to time".
- **Shape of the growth (Figure 4).** Figure 4 plots "the standard deviation of the time
  series of the velocity of each car". When the leader is slow it "increases almost linearly
  with car number (Figure 4A)". At higher leader speeds it "becomes increasing in a concave
  way, i.e., the curve of" it "bends downward and the increment rate decreases (Figures
  4B–4D)". The symbol for it is lost in the XML.
  - Values read from the rendered figure, so approximate. At 7 km/h it runs from about
    0.1 m/s at car 1 to about 1.0 m/s at car 25. At 15 km/h, about 0.4 to 1.8 m/s, roughly
    straight. At 30 km/h, about 0.4 to 1.8 m/s. At 40 km/h, about 0.45 to 1.9 m/s, both
    curving. At 50 km/h, about 0.6 to 1.8 m/s with wide scatter.
- **Classical models (Discussion).** The optimal velocity, full velocity difference,
  intelligent driver and inertial models, with stated parameters and noise, gave curves that
  "increase in a convex way, which is qualitatively different from the experimental ones".
  The IDM used vmax = 80 km/h, T = 1.6 s, a = 0.73 m/s², b = 1.67 m/s², s0 = 2 m.
- **"2D" models.** Letting the desired time headway wander made the growth concave. In the
  2D IDM, T is "a uniformly distributed random number between" two bounds, 0.5 s and 1.9 s,
  changing at rate p = 0.15 s⁻¹. "As for the 2D ID model, the growth of the disturbances is
  not only qualitatively but also quantitatively in good agreement with the experimental
  ones".
- **Model predictions, not observations.** In a 600-car 2D IDM simulation, "when vl is large
  (e.g., 65 km/h), the traffic flow is quite stable. With the decrease of vl, the traffic
  flow becomes unstable and traffic jams appear more and more frequently." These "need to be
  validated or invalidated in future work".
- **Limitation (Conclusions).** The stationary state lasted "only about 2 minutes when the
  leading car moves with the velocity of 55 km/h". "Thus, the features of high-speed traffic
  flow have not been revealed."

## Defects noticed

- **One day, one road, 25 drivers.** All runs were on one January day in one city; the
  drivers were recruited and knew they were in an experiment.
- **The leader was not perfectly steady below 45 km/h.** It had no cruise control there, so
  part of the spread at car 1 is the leader's own wobble, which the followers then inherit.
- **Speeds are speedometer settings.** Actual speeds were lower than the labels, by an amount
  not given.
- **The Figure 4 values are read from an image.** The text gives no numbers for the standard
  deviations, and the curve fits are described only as "possible curve fits".
- **Concave against convex rests on 25 points per speed.** No statistical test of curvature
  is reported.
