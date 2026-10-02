---
name: Fian 2025 — Road characteristics and lateral passing distance from bicycle-mounted sensors in Austria
description: "Cross-sectional analysis of 11,399 overtaking events recorded by volunteer cyclists' OpenBikeSensor units and matched to Austria's national road graph, relating passing distance to road width, speed limit, road class and infrastructure type with nonparametric tests. Read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12787887/fullTextXML
    description: Europe PMC full text (PMC12787887), CC BY 4.0, as read
  - kind: url
    value: https://doi.org/10.3390/s26010087
    description: publisher DOI
---

T. Fian, G. Hauger, A. Soteropoulos, V. Zuser and M. Scheibmayr, "A Sensor-Based and
GIS-Linked Analysis of Road Characteristics Influencing Lateral Passing Distance Between Motor
Vehicles and Bicycles in Austria." *Sensors* 26(1) (2026) 87, published online 22 December
2025. Authors, title, journal, volume, issue, article number and date are from Crossref.

**What was read:**
- **Data** (§2.1): OpenBikeSensor units, "a bicycle-mounted unit equipped with two ultrasonic
  sensors and a GPS module", with handlebar width subtracted so values are clearance "between
  the overtaking vehicle and the outer end of the bicycle’s handlebar". Events are "explicitly
  confirmed by the rider via a button press". 11,399 events; "any LPD of ≤0.30 m" was excluded
  as implausible. Points matched to the nearest road segment within a 1 m buffer.
- **Variables** (§2.2): "Lane width: Road segment width at the location of the overtaking
  event [m]", from the national road graph.
- **Table 2**: passing distance mean 1.589 m rural (n = 1,222) and 1.439 m urban (n = 10,177);
  medians 1.580 and 1.400. Road width median 6.5 m rural and 7.0 m urban, IQR 1.0 and 2.0 m,
  range 3.5–13.2 m rural and 1.0–22.0 m urban; missing for 109 rural and 2,354 urban events.
- **Compliance** (§3.1.2, Fig. 3): against Austria's 2023 minimums of 1.5 m urban and 2.0 m
  rural, "Observed compliance rates (urban: 40%; rural: 19%)".
- **Table 5**, urban infrastructure type, mean (n): roadway 1.430 m (6,888); multi-purpose
  (advisory) bike lane 1.069 m (35); bicycle lane 1.206 m (7); contraflow bicycle lane 0.865 m
  (4); tram track 1.339 m (110). Roadway against multi-purpose lane: Holm-adjusted p < 0.001.
  Kruskal–Wallis effect size ε² = 0.006.
- **Table 4**, road configuration: divided road (not motorway) urban 1.677 m (183), undivided
  urban 1.431 m (7,527), undivided rural 1.582 m (1,099).
- **Table 6**, Spearman ρ with passing distance, urban then rural: speed limit 0.084, 0.217;
  road width 0.062, 0.164; number of lanes 0.089, −0.045 (p = 0.136).
- **Limitations** (§4): volunteer, opportunistic data; no motor-vehicle speed; no record of
  the cyclist's lateral position before the pass.

**Defects noticed:**
- The variable is called "lane width" but defined as road segment width; its medians of
  6.5–7.0 m are whole cross-sections. An urban minimum of 1.0 m is implausible for a road.
- The Discussion says cycle lanes are "associated with greater overtaking distances"; Table 5
  shows every bicycle-lane type below the plain roadway, on 4 to 35 events.
- Excluding passes of 0.30 m or less removes the closest passes, and passes the rider did
  not confirm are missing, so the low tail is undercounted by an unknown amount.
- **Date of the law.** The Introduction (§1) says "In March 2023, the Austrian Straßenverkehrsordnung (StVO) [ 23 ]
  was revised to mandate a minimum overtaking distance", and the abstract speaks of "Austria’s
  2023 legal thresholds". The federal legal information system gives § 15(4) with these
  minimums in force from 1 October 2022, by BGBl. I Nr. 122/2022; see
  [StVO 1960 § 15](austria-stvo-1960-s15-overtaking.md). Whether any of the sensor data
  predate the rule is not stated here.
- Correlations are bivariate. Speed limit, road width and road class rise together, so
  none of the ρ values isolates one of them.
