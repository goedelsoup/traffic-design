---
name: "Quistberg, Thompson, Curtin, Rivara & Ebel 2019 — Impact of automated photo enforcement of vehicle speed in school zones: interrupted time series analysis"
description: "Hourly speed and violation counts from the in-road loops of seven fixed school-zone cameras at four Seattle elementary schools, during school travel hours, November 2012 to January 2015. A five-week warning period is compared with the period when citations were mailed, using multilevel mixed models. Read in full from the PMC author manuscript."
type: paper
obtained: true
retrieved: 2026-10-20
location:
  - kind: url
    value: https://pmc.ncbi.nlm.nih.gov/articles/PMC6445786/
    description: "PMC author manuscript NIHMS1000510, read as XML through NCBI efetch (sha256 59060267…)"
  - kind: identifier
    value: doi:10.1136/injuryprev-2018-042912
    description: "the published article, Injury Prevention 25(5):400–406, October 2019; first online 2 October 2018; not fetched"
---

D. Alex Quistberg, Leah L. Thompson, James Curtin, Frederick P. Rivara and Beth E. Ebel,
"Impact of automated photo enforcement of vehicle speed in school zones: interrupted time
series analysis", *Injury Prevention* 25(5):400–406, 2019. University of Washington, Seattle
Children's Research Institute and the Seattle Department of Transportation. The author
manuscript was read, so the published pages may differ in wording.

## What was read

- **Sites** (Methods): four elementary schools, picked from 15 by the city for their higher
  speeding in school travel hours. Before the cameras, 85th-percentile speeds in those hours
  were 34–36 mph, and 5–22% of vehicles exceeded 40 mph. The school-zone limit is 20 mph.
  Flashing beacons were already in place. Each school had two fixed cameras on "adjacent
  arterial streets", one facing each direction. A "Photo Enforced" sign was added to the
  beacons.
- **Where speed was measured** (Methods): by the pairs of inductive loops installed with each
  camera. So every speed in the paper is a speed at the camera. No speeds were measured up or
  down the street. One camera failed and was dropped, leaving seven.
- **Periods** (Methods): warning letters from 1 November to 9 December 2012, then $189
  citations from 10 December 2012 to 15 January 2015. The loops went in with the cameras, so
  there are no data from before them. There were no comparison schools.
- **Hours** (Table 1): 1,831 hours in the warning period, 24,669 in the citation period. Mean
  speed was 25.7 mph (SD 3.9) in the warning period and 24.2 (4.5) in the citation period.
  Mean maximum violation speed was 35.5 and 33.8 mph. Violations per 1,000 vehicles were 13.0
  and 6.4. Volume was 498 and 480 vehicles an hour.
- **Main model** (Table 2), citation period against warning period:

  | Outcome | Mean difference (95% CI) |
  |---|---|
  | Mean speed (mph) | −1.12 (−1.64 to −0.60) |
  | Maximum violation speed (mph) | −2.14 (−2.87 to −1.42) |
  | Mean violation speed (mph) | 0.072 (−0.095 to 0.24) |
  | Violations per 1,000 vehicles | −6.13 (−10.1 to −2.17) |
  | Vehicles an hour | 37.1 (−10.4 to 84.7) |

  The standardised violation rate ratio was 0.53 (0.42–0.66) (Abstract; Results).
- **By year** (Table 3), each against the warning period:

  | Outcome | Year 1 | Year 2 |
  |---|---|---|
  | Mean speed (mph) | −1.07 (−1.62 to −0.52) | −0.072 (−0.46 to 0.31) |
  | Maximum violation speed (mph) | −1.53 (−2.24 to −0.82) | −0.95 (−1.36 to −0.54) |
  | Violations per 1,000 vehicles | −3.95 (−7.60 to −0.30) | −3.22 (−4.09 to −2.36) |

  Year 1 runs from 10 December 2012 to 31 October 2013.
- **Other hours** (Results): mean speed in school travel hours was 4.75 mph (3.86–5.65) lower
  than in other hours. Within school travel hours, the citation period was still 0.80 mph
  (0.54–1.06) lower. Volume in other hours rose 6%. The authors say speeds fell in both kinds
  of hour, but more in school travel hours (Discussion).
- **Pattern** (Results): violation rates fell gradually and "spike[d] after weekends, school
  breaks, and summer vacation periods". The spikes shrank over time.

## Defects noticed

- **No baseline before the cameras, and no comparison schools.** The reference is a five-week
  warning period with the cameras, signs and letters already in place. The authors call the
  estimate conservative. The warning period was also all autumn.
- **Speeds only at the camera.** Nothing shows whether drivers slowed along the rest of the
  street, or only over the loops.
- **The year-2 mean speed is not sustained in the table.** The text says the mean speed
  "remained steady during the second citation year". Table 3 gives year 2 at −0.072 mph,
  with an interval spanning zero, against the warning period. Only the violation rate and the
  maximum violation speed stayed down.
- **Aggregates only.** The data are hourly means and counts by speed. The violation threshold
  was withheld at the police's request.
- **Four similar arterial sites**, chosen for their speeding, in one city. Crashes were too few
  to study.
