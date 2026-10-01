---
name: Nassereddine 2025 — cyclists yielding to pedestrians at an unsignalized zebra crossing in Germany, from drone video
description: "Drone trajectories (inD dataset) at one zebra crossing at Bismarck Str./Schloss Str., July 2019, 242.6 min: 107 leading-cyclist–pedestrian interactions, 59% of cyclists yielded; yielding modelled against entry speed, speed reduction, path change and proximity, and clustered into yielders and non-yielders. Open-access full text read via Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://doi.org/10.1038/s41598-025-20585-7
    description: Scientific Reports 15, 38500 (2025); title, author, volume and article number confirmed with Crossref
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12586454/fullTextXML
    description: Full text as read (PMC12586454, CC BY 4.0); tables were read from the XML, where some variable names in table rows were lost
---

H Nassereddine. "Assessment of cyclists yielding to pedestrians at an unsignalized zebra
crossing in Germany using drone video." *Scientific Reports* 15 (2025) 38500.

**What it reports (verified):**
- Data: "On two mid-weekdays in July 2019 (Tuesday and Wednesday) ... A total of 604
  pedestrians crossing on the zebra crossing and 1,125 cyclists passing through were recorded
  during the 242.6 min of video data. Of these, 107 cyclist-pedestrian interactions of
  interest were identified." Weather sunny/clear, before sunset. Single site: the
  unsignalized intersection of Bismarck Str. and Schloss Str., "a two-way street with one
  lane in each direction" (Limitations); "The speed limit at this intersection was 50 km/h" (Methods).
- Only a leading cyclist meeting a single pedestrian or group, with no vehicle influence, was
  kept. The cyclist zone is 30 m, "starting 5 m (16.5 ft) before the pedestrian crossing and
  extending 25 m beyond it" (Methods).
- Measures: OTT (cyclist obstructed travel time, the time to traverse the zone) mean 8.48 s,
  range 3.28–16.64; TTCP (time from cyclist zone entry to pedestrian arrival at the conflict
  point) mean 6.74 s, range 2.28–12.60; cyclist entry speed mean 5.20 m/s (2.21–9.00);
  deceleration mean −0.96 m/s²; pedestrian speed mean 1.57 m/s (Table 2).
- Table 3: pedestrian started within the zebra 87%; pedestrian groups 25%; cyclist path
  change 21%; cyclist speed reduction 63%; interaction close 81 (76%), far 26 (24%); yielded
  63 (59%), did not yield 44 (41%).
- "among the cyclists who yielded to pedestrians, 29% did so when the pedestrians were still
  approaching the zebra crossing and had not yet started crossing ... among the cyclists who
  did not yield to pedestrians, 45% had close interactions with pedestrians ... 75% did not
  yield when the pedestrians were already on the zebra crossing."
- Final yielding model, as reported: higher entry speed, a path change and a far interaction
  lowered the odds of yielding; speed reduction and a pedestrian already on the zebra raised
  them (Table 4 and text).
- OTT linear model (Table 5): R² 0.8786 on 100 df; positive on TTCP (0.92 s per s) and speed
  reduction (+1.83 s), negative on entry speed (−0.44), deceleration (−0.71), direction
  (−0.49) and far interaction (−2.02). The row labels were lost in extraction; this mapping
  follows the order of the text.
- Clusters (ClustMD, two groups): cluster 1, n = 37, yielding 11%, far interactions 65%;
  cluster 2, n = 70, yielding 90%, far interactions 3%; mean entry speed 5.67 against 4.96
  m/s.
- The author's limitations: one German site, 107 interactions, no demographics, no glare or
  phone-use data, and surrogate measures that are "proxies rather than direct measures of
  crash risk."

**Defects:**
- The reported null deviance, 25.91, equals 107 × p(1−p) with p = 63/107 (25.906). That is
  the total sum of squares of a 0/1 outcome. A binomial null deviance would be about 144.9.
  So the "logistic" model looks fitted as a Gaussian linear-probability model. Its
  coefficients (about ±0.07–0.23) and "odds ratios" should then be read as probability
  changes, not odds ratios. [inference]
- The odds-ratio intervals do not follow from the printed estimates and standard errors.
  For example, the intercept row has estimate 1.01 and SE 0.25 but prints an interval of
  1.68–4.52. [inference]
- Table 1's two sessions last 135.16 and 104.40 min, which sum to 239.56 min, not the 242.6
  min stated twice in the text. Its counts do sum: 335 + 269 = 604 pedestrians, 620 + 505 =
  1,125 cyclists and 54 + 53 = 107 interactions. The drones flew 16:00–19:15 on day 1 and
  16:00–18:00 on day 2 (Data collection). [verified]
- One Table 3 row is garbled ("No | 1 | 16%" under a "Yes 63, 59%" row). The text also has
  "Cases 2 and 2" for a pair of mirror-image cases. [verified]
- The direction of "deceleration" in Table 5 is ambiguous. Deceleration is recorded as
  negative, so whether "more abrupt" means a larger or smaller coefficient-scaled value
  cannot be told from the text. [inference]
