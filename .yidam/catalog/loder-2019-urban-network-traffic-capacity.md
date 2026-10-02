---
name: "Loder, Ambühl, Menendez & Axhausen 2019 — Understanding traffic capacity of urban networks"
description: "Macroscopic fundamental diagrams estimated from loop detectors in 107 regional road networks of 41 cities, mostly in Europe; the critical vehicle accumulation and network capacity at each, and a two-stage least squares model of both on road density, route redundancy, signal density and bus service from OpenStreetMap; read in full from Europe PMC, supplement not read."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: identifier
    value: doi:10.1038/s41598-019-51539-5
    description: Scientific Reports 9, 16283 (2019)
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6841661/fullTextXML
    description: Europe PMC full text (PMC6841661), CC BY, as read
---

A. Loder, L. Ambühl, M. Menendez and K. W. Axhausen, "Understanding traffic capacity of
urban networks." *Scientific Reports* 9, 16283 (2019). Bibliographic details from Crossref.
The main text and Methods were read. The Supplementary Information, with each network's MFD
and the robustness tables, was not.

## What the source says

- **The critical point.** "Traffic in an urban network becomes congested once there is a
  critical number of vehicles in the network." (Abstract.) "congestion is defined as the
  state when increasing the number of vehicles decreases travel production." "The MFD
  relates the vehicle accumulation in an urban network n (vehicles) to the travel production
  P(n) (vehicle-km h−1) with a smooth and reproducible curve exhibiting a maximum P*". "If
  n > n*, the network is congested and production decreases". (Introduction.)
- **Where it holds.** "MFDs exist and are well-defined in roughly homogeneously congested
  networks". "They tend to cover areas less than 10km2 in size". (Introduction.)
- **The data.** "with data from 41 cities worldwide, including 107 regional networks".
  "billions of vehicle observations from stationary traffic detectors". (Introduction.)
  Detectors were on "trunk, primary, secondary, and tertiary roads", with a "typical duration
  of 300 seconds" per interval. Speeds were calibrated to the Google Directions API: "we use
  Google Directions API to provide reference speed levels". (Methods.)
- **Size of the critical point.** Across the 107 networks, capacity averaged 12,236 ± 5,513
  vehicle-km per hour per km² and critical accumulation 653 ± 308 vehicles per km² (mean ±
  SD). "in some regions, car drivers can experience low speeds, but against intuition, the
  network is not macroscopically congested." The critical speed has "mean 18.8 km/h"
  (Fig. 2 caption). The spread is "consistent with the traffic physics literature19 that
  predicts that critical accumulation does not exceed one third of the jam accumulation."
  (Results.)
- **What explains it.** Four variables: road network density R in lane-km per km², network
  redundancy as average betweenness centrality, signalised intersections and roundabouts per
  network-km I, and bus production density B. "We find that we can significantly explain
  around 90% of the observed critical point variation with just four exogenous variables
  describing bus and road network topology." (Results.)
- **Diminishing returns.** "the elasticity of R on the critical accumulation is
  significantly different from one, with ε ≈ 0.8." Table 1 gives 0.839, 95% CI [0.727;
  0.950]. "the elasticity of n* is not statistically significantly different from one,
  meaning that efforts to increase the critical accumulation affect capacity
  proportionally." (Results.)
- **Directions expected.** "we expect that n* increases with R", that "n* decreases with bc",
  that "the interaction of I and R has a negative effect on P*", and that "P* should decrease
  with B". "buses are usually larger than cars and can behave as either stationary
  bottlenecks at bus stops, or as moving bottlenecks when driving". (Results.)
- **Pedestrians.** "More intersections provide more right of way to pedestrians and a
  concentration of vehicular traffic on few routes could mean less negative car
  externalities for non-vehicular modes elsewhere in the network." (Results, on Fig. 5.)
- **Limits stated.** "our sample is still relatively small and mostly located in Europe".
  "we cannot consider some topological and operational features (e.g. intersection design,
  transit priority)". "we do not cover traffic control." "We do not consider city-specific
  factors, e.g. bicycle policies". (Discussion, Results.)

## Defects noticed

- **Table 1 could not be read cell by cell.** In the full text as read, the coefficient
  column for critical accumulation has five values against six covariate rows, so which
  coefficient belongs to which variable is not certain. This entry uses the text and the
  elasticities, not the coefficients.
- **Two R² for the same plot.** The text gives R² = 0.91 for capacity against critical
  accumulation; the Fig. 2 caption gives 0.92.
- **An impossible input in Fig. 5.** The caption fixes betweenness centrality at −2. The
  variable is a share of shortest paths, with a sample mean of 0.084, and cannot be negative.
- **A spacing that is a density.** I is described as "the average distance between or
  spacing of signalized intersections", but its unit is signals per network-km, and Fig. 3
  calls it "intersection density".
- **Speeds are not measured.** Loop detectors here do not give speeds; each MFD is scaled to
  match Google API speeds in its fastest hour.
- **Main roads only.** Residential and service roads are left out of both the detectors and
  the network measures, so pedestrian streets and side streets are outside the result.
- **Cross-sectional.** 107 networks compared at one time; no network was changed and
  measured again, so "predictable" means across cities, not after an intervention.
- **Data on request.** The data are "available from the authors upon request".
