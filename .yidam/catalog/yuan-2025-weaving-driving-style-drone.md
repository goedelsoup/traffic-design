---
name: "Yuan, Huang, Su & Fu (2025) — Driving style diversity in highway weaving areas"
description: "Drone video of seven highway weaving sections in China (200–630 m long, 12,707 complete trajectories) clustered into aggressive, moderate and conservative driving by speed and acceleration; the mix of styles varied strongly between sites and was associated with weaving length, headway, heavy-vehicle share and the share of vehicles weaving, though length is confounded with design speed and only two sites were 300 m or longer."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: identifier
    value: doi:10.1371/journal.pone.0336040
    description: publisher DOI
  - kind: identifier
    value: pmc:PMC12674577
    description: full text read via Europe PMC fullTextXML, including Tables 1–8; CC BY 4.0
---

Z. Yuan, Z. Huang, X. Su and P. Fu (2025). Driving style diversity in highway weaving areas:
A drone-based analysis of population distribution patterns and operational parameter
relationships. *PLOS ONE* 20(12), e0336040. doi:10.1371/journal.pone.0336040. Bibliographic
details from Crossref.

## What was read

The full text and Tables 1–8. The figures and the aerial photographs in Table 1 were not
read as images.

- **Sites and data.** "7 typical highway weaving areas as research subjects from Yunnan,
  Guangdong, Jiangsu provinces and Shanghai municipality in China". Video was taken "during
  daytime hours (9:00–17:00) under clear weather conditions with good visibility on weekdays".
  Trajectories were extracted "at a temporal frequency of 3 Hz", and "completeness filtering
  removed trajectories that did not traverse the entire weaving section from entry to exit".
  "a total of 12,707 complete vehicle trajectories were obtained."
- **Table 1, the sites.** Lanes are given as ramp–mainline–ramp.

  | Zone | Lanes | Weaving length (m) | Mainline design speed (km/h) | Trajectories | Average headway | HVR | DR | MR |
  |---|---|---:|---:|---:|---:|---:|---:|---:|
  | 1 | 1-3-2 | 280 | 120 | 2068 | 1.270 | 0.199 | 0.073 | 0.223 |
  | 2 | 2-3-2 | 240 | 100 | 2798 | 1.177 | 0.212 | 0.199 | 0.272 |
  | 3 | 2-3-2 | 200 | 100 | 1639 | 1.313 | 0.177 | 0.212 | 0.226 |
  | 4 | 2-3-1 | 630 | 80 | 142 | 1.490 | 0.024 | 0.068 | 0.394 |
  | 5 | 2-3-2 | 500 | 80 | 1204 | 1.403 | 0.029 | 0.393 | 0.057 |
  | 6 | 1-3-2 | 240 | 80 | 2623 | 2.017 | 0.082 | 0.123 | 0.093 |
  | 7 | 2-3-1 | 220 | 80 | 2233 | 2.089 | 0.051 | 0.108 | 0.144 |

  HVR is the heavy-vehicle ratio, DR the diverging ratio and MR the merging ratio. Headway is
  in seconds (§ on traffic operating parameters, "headway time < 1.3s").
- **Styles.** Gaussian mixture clustering on six speed and acceleration features gave
  "aggressive (23.5%), moderate (58.9%), and conservative" (17.6%). Aggressive driving
  averaged "71.2 km/h" with "longitudinal 0.604 m/s², lateral 0.455 m/s²"; conservative was
  marked by "extremely low lateral acceleration (0.120 m/s²)".
- **Table 3, the mix by site (%).** Aggressive / moderate / conservative: zone 1, 21.4 / 78.5 /
  0.1; zone 2, 23.4 / 75.8 / 0.8; zone 3, 65.7 / 34.3 / 0; zone 4, 0.8 / 32.4 / 66.8; zone 5,
  1.9 / 30.6 / 67.5; zone 6, 13.3 / 86.1 / 0.6; zone 7, 12.1 / 87.8 / 0.1.
- **Table 4, by path.** Aggressive share was 18.2% for through-mainline vehicles, 32.8% for
  merging, 26.1% for diverging and 15.4% for through-ramp. Conservative share was 35.8% for
  heavy vehicles and 16.1% for passenger cars.
- **Weaving length (Table 5).** "300m appears to represent a potential transition point":
  the five zones under 300 m averaged Shannon entropy 0.513, and zones 4 and 5 averaged 0.687;
  "The significance test results (t = −2.112, p = 0.088) are at a marginally significant
  level". Weaving length against entropy: "r = 0.629, p = 0.131".
- **Headway.** "there is a strong negative correlation between headway time and Shannon
  entropy (r = −0.760, p = 0.047)". Table 6 gives the most mixed styles at 1.3–1.6 s
  (entropy 0.672) and the least at over 1.6 s (0.404).
- **Weaving complexity.** Table 8's complexity is DR plus MR. "The strong positive
  correlation between weaving complexity and Shannon entropy (r = 0.909, p = 0.005)".
- **Secondary claim, not read here.** "AASHTO design guidelines have historically recommended
  minimum weaving section lengths of approximately 300m (1000 ft) between successive ramp
  terminals". No AASHTO document is cited for it in the passage.

## Defects noticed

- **Seven sites, and length is confounded.** The authors say the 300 m point "is based on
  limited sampling and should be considered preliminary". Only zones 4 and 5 are 300 m or
  longer. Both have a design speed of 80 km/h and heavy-vehicle shares under 3%. Zones 1–3,
  the short sites with most aggressive driving, have design speeds of 100–120 km/h and
  heavy-vehicle shares of 18–21%. Length, speed and vehicle mix cannot be separated here.
- **Zone 4 is small.** It has 142 trajectories, against 1,204 to 2,798 at the other sites.
- **Style is defined by the manoeuvre.** Styles are clusters of speed and acceleration
  measured inside the weaving section. A vehicle that must merge or change lanes there
  will show more lateral and longitudinal acceleration. So part of what is labelled
  "aggressive" may be the task the site sets, not the driver.
- **No safety outcome.** No conflicts or crashes were counted. The opening claim that weaving
  areas have "substantially higher accident rates" rests on cited work not read here.
- **Small inconsistencies.** The text calls zone 5 the one "with the highest complexity
  (0.450)", but Table 8 gives zones 2 (0.471) and 4 (0.462) higher values. Zone 4's
  conservative share is 66.8% in Table 3 and 66.9% in the text and Table 8.
- **Daytime, clear weather, one country.** The authors list this as a limitation.
