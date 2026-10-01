---
name: Schumann et al. 2025 — route choice of shared e-scooter riders from city-scale GPS data in Mannheim/Ludwigshafen
description: "Scientific Reports 15:24175; 14,029 map-matched Lime e-scooter trips from summer 2021 fitted with path-size logit route choice models; cycle lanes and cycle tracks cut perceived distance by 51–134%, riders used one-way streets against the flow and pedestrian areas although both were illegal; full text read."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12234682/fullTextXML
    description: Europe PMC full-text XML (read in full, including Tables 4–6)
  - kind: url
    value: https://doi.org/10.1038/s41598-025-06938-2
    description: publisher DOI
---

H.-H. Schumann, H. He, A. Meister, A. Natapov and M. Quddus, "City-scale GPS data reveals
impact of spatial configuration and dedicated infrastructure on e-scooter route choice."
*Scientific Reports* 15, article 24175, published 7 July 2025. Authors, title, journal, volume,
article number and date are from Crossref. The XML carries no page breaks, so locations below
are given by section and table. Open access under CC BY 4.0.

**What was read:** the whole article.
- **Data** (Methods, Tracking data). "Tracking data from 31,154 trips made with shared
  e-scooters during the period 1st June to 31st August 2021 in the twin city of
  Mannheim/Ludwigshafen", provided by Lime, with GPS fixes "at intervals between 1 and 120 s".
  Trips averaging under 0.5 m/s or over 6 m/s, "which represent walking speed and the legal
  speed limit, respectively", were removed. After map-matching and further filtering, "14,029
  trips' records are used for the model estimation process."
- **Network** (Table 6, from OpenStreetMap). Roads 3,580.0 km, of which 36.5 km with a bicycle
  lane and 497.1 km one-way (45.7 km with bicycles allowed contraflow); bicycle track 404.3 km
  (105.0 km one-way); pedestrian space 716.6 km. Motorways and dual carriageways were omitted.
- **Time periods** (Results). On average 2.6 trips per hour; each hour of the week was classed
  as low or high e-scooter traffic, giving four periods: weekday and weekend, low and high.
- **Model** (Results, Table 4). Path-size logit models. "the consistently negative length
  parameters confirm behavioural validity". "Most infrastructure attributes, particularly the
  separation between bicycle infrastructure and motorised traffic, increase the odds of an
  alternative being selected." Contraflow on a one-way road, "whether legally permitted or
  not—is consistently associated with lower choice probabilities."
- **Value of distance** (Table 5; Results). The indicator is β_k / β_length; a negative value
  "suggests a reduction of the perceived distance". Cycle lane −0.51 to −1.34; cycle track
  −0.70 to −1.26; shared lane −0.27 to −2.08; pedestrian space −0.22 to +0.28. Cycle lanes and
  tracks "consistently reduce the perceived distance by at least 51% (in the case of Weekday
  High Traffic Model 1), and at most by 134% (for the Weekday Low Traffic Model 4). The latter
  value suggests an overcompensation of the negative impact of route length".
- **Illegal riding** (Results; Discussion). "only 36% of all observed trips did not use a one-way
  road illegally in a contraflow direction." "despite e-scooter use in pedestrian areas being
  illegal in the study region, the data reveal an average of 209 m per trip in such spaces,
  with fewer than 30% of trips avoiding pedestrian areas entirely." The data do "not
  distinguish between ridden and pushed e-scooters".
- **Pedestrian space by period** (Discussion). "Pedestrian areas are preferred during weekday
  low-traffic periods, likely as a way to avoid congested roadways, but are avoided during
  weekday as well as weekend high-traffic times." The weekend effects are inconsistent between
  Model 1 and Model 4 (Results).
- **Limits** (Discussion). The data are "likely to be affected by the events surrounding
  Covid-19"; motor-vehicle volumes, slope and rider characteristics were not in the models;
  private e-scooter riders "may have different preferences than shared e-scooter users".

No trip speeds are reported beyond the filter bounds, and the high-traffic periods are defined
by e-scooter trips, not by motor traffic.
