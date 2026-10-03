---
name: "Arhin et al. 2019 — STOP-sign compliance at all-way stop intersections near signalized intersections, Washington DC"
description: "IJERT 8(7) video study of 13,956 drivers at 57 all-way stop intersections within 142-885 ft of a signal in the District of Columbia in 2017; a full stop of at least 1 s at the stop bar averaged 69.84% across sites, lower nearer the signal."
type: paper
obtained: true
retrieved: 2026-10-03
ttl_days: 1825
location:
  - kind: url
    value: https://www.ijert.org/research/predicting-stop-sign-compliance-at-all-way-stop-intersections-in-close-proximity-to-signalized-intersections-IJERTV8IS070231.pdf
    description: "Article PDF from the publisher, IJERT Vol. 8 Issue 07, July 2019, pp. 1021-1026, CC BY 4.0; read in full"
  - kind: url
    value: https://www.ijert.org/predicting-stop-sign-compliance-at-all-way-stop-intersections-in-close-proximity-to-signalized-intersections
    description: Publisher landing page for the article
---

Stephen A. Arhin, Adam Gatiba, Melissa Anderson and Melkamsew Ribbisso, "Predicting STOP-Sign
Compliance at All-Way Stop Intersections in Close Proximity to Signalized Intersections",
*International Journal of Engineering Research & Technology* 8(7), July 2019, pp. 1021–1026.
Howard University Transportation Research Center, funded through the US DOT University
Transportation Centers program and the Mineta Transportation Institute. Cited by journal page.

## What was read

The whole article.

- **Design (p. 1023).** Thirty segments on arterial and collector roads in the District of
  Columbia. Each had at least two signalized intersections and one all-way stop. Video was
  recorded on Tuesdays to Thursdays, April to December 2017. Compliance was coded for the
  10:00–13:00 off-peak period: "A vehicle was in compliance if it came to a complete stop at
  the STOP bar for at least one (1) second before proceeding through the intersection."
  "In all, 13,956 observations were made at 57 AWSC intersections."
- **Results (p. 1024, Table 1).** The compliance rate had a mean of 69.84%, standard deviation
  10.53%, range 55.00–92.27%, 95% CI 66.99–72.68%. Distance to the signal averaged 461 ft,
  range 142–885 ft.
- **Model (pp. 1024–1025).** CR = 99.99 − 66.907 exp(−0.002 D), with D in feet, R² 0.738 and
  MAPE 6.1%. "The closer the AWSC intersection is to the upstream/downstream signalized
  intersection, the lower the CR." To reach 95%, it "should be approximately 1,300 feet away".
- **Mechanism, as the authors put it (p. 1025).** "Drivers generally tend to 'speed through'
  AWSC intersections if the signalized intersection on approach has a green interval".
- **Limits (p. 1026).** "This model may not be applicable to other jurisdictions".

## Defects

- Every site lies within 885 ft of a signal, so the 69.84% is not a rate for all-way stops in
  general. The 1,300 ft figure extrapolates past the data.
- Off-peak hours only. Vehicles with no conflicting traffic are not separated from those with
  it, and pedestrians are not reported.
- The mean appears to be a mean of site rates, not of vehicles. The ANOVA (Table 3) has 55
  observations, while the abstract and methods say 57 intersections. The k1 coefficient is
  given as −66.900 in Table 2 and −66.907 in the model.
- The paper says the video covered "a 6-months period" (p. 1025), but the methods say April
  to December 2017 (p. 1023).
- The paper was not checked for whether it went through peer review.
