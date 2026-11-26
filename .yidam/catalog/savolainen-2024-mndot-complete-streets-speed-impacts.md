---
name: "Savolainen, Gates, Imosemi, Gupta, Gupta & Megat-Johari 2024 — Complete Streets Speed Impacts"
description: "MnDOT report 2024-13 (Michigan State University). Lidar speed trajectories on 19 Minnesota corridors, 48 sites, as rural two-lane highways enter towns. One random-effects regression sets the posted limit and each geometric feature against each other on the same corridors. Read from the ROSAP PDF for its data, Table 5 and limitations."
type: report
obtained: true
retrieved: 2026-11-26
ttl_days: 1825
location:
  - kind: url
    value: https://rosap.ntl.bts.gov/view/dot/75514/dot_75514_DS1.pdf
    description: "ROSAP copy of the final report, extracted with pdftotext; chapters 4–6 read, the appendix speed profiles not read"
  - kind: identifier
    value: "mndot:2024-13"
    description: "Minnesota Department of Transportation research report number 2024-13; no DOI was found in the text read"
---

Peter T. Savolainen, Timothy J. Gates, Sunday Imosemi, Nischal Gupta, Gagan Gupta and
Usamah Megat-Johari, *Complete Streets Speed Impacts*, Minnesota Department of Transportation
report 2024-13. No licence statement was found in the text read. This entry paraphrases and
quotes only short phrases.

## What was read

- **Data** (chapters 4–5): handheld lidar on 19 corridors and 48 sites, October 2022 and
  August 2023. The approaches run from 60 mph rural highway into towns, with limits of 25–60 mph.
  3,372 vehicles, with 111,503 speeds interpolated every 50 ft. Turning vehicles and vehicles held
  by signals were removed. About a third of the length was rural, 57% suburban and 11% urban.
- **Model** (section 5.3.1): linear regression of each vehicle's speed at each point. It has a
  random effect for site and one for vehicle within site. Each feature is a 0/1 indicator over
  the length where it is present.
- **Table 5:** intercept 64.47 mph, for the far-upstream 60 mph segment.
  - *Limits*, against that baseline: 60 mph within 0.5 mi of town −8.31, 55 −9.20, 45 −16.91,
    40 −18.33, 35 −23.76, 30 −28.12, 25 −35.42 mph. In the text, "a 5 mph speed limit
    reduction corresponded with a reduction in mean speeds of 3 to 5 mph".
  - *Features*: single-lane roundabout within 500 ft −6.96, raised median −3.10, on-street
    parking −1.71, depressed median −1.33, crosswalk −1.27, curb and gutter −0.98, two-way
    left-turn lane −0.71, minor-road stop control −0.18, bike lane +0.39 mph. All have
    p < 0.001.
  - *Distance bands*: speeds fall from about 1,000 ft upstream of the limit sign, by 5.7 mph
    by the last 100 ft. They keep falling for about 400 ft past the sign.
- **Lane and shoulder width** (section 5.3.1, Figures 8–9): lanes were all 11 or 12 ft, and
  with other factors held there was no significant difference between them. Speed rose about
  0.1 mph per foot of shoulder.

## Defects

- The limit coefficients carry whatever the town adds that the model does not measure, such as
  buildings, driveways and pedestrians. The report notes that features "would tend to be
  introduced in combination with the speed limit reduction". So a limit coefficient is the
  limit together with the town, not the sign alone.
- Mostly rural and suburban roads, so narrow lanes were never sampled. Bus stops, bus lanes
  and isolated islands were absent or too rare to estimate (section 6.2).
- Daytime only. Bike-lane corridors had almost no cycling while the data were taken.
- Few sites carried some of the features. Roundabouts covered 3% of the length and crosswalks 2%.
