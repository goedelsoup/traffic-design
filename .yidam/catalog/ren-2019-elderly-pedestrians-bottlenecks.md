---
name: Ren et al. 2019 — Older pedestrians passing through bottlenecks
description: "Laboratory experiment in Hefei, March 2018: 73 volunteers from a senior centre, aged 52–81, walked from a holding area through a short exit 0.5–1.8 m wide, one run per width (11 runs), filmed from above and tracked; lane formation, time lapses between passages, flow against width, clog statistics and waiting time. arXiv preprint read in full."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/1912.07935v1
    description: arXiv preprint v1, 17 December 2019, 15 pages, as read
  - kind: url
    value: https://doi.org/10.1088/1742-5468/ab4fdf
    description: publisher DOI (not read)
---

Xiangxia Ren, Jun Zhang, Shuchao Cao and Weiguo Song, "Experimental study on elderly
pedestrians passing through bottlenecks." *Journal of Statistical Mechanics: Theory and
Experiment* 2019(12), 123204. Authors, title, journal, issue, article number and DOI are from
Crossref. The arXiv title is "Experimental study on the elderly pedestrians passing through
bottlenecks".

**What was read:** the whole arXiv v1 preprint. It is not the version of record.

## Set-up (§2)

- **Participants.** "73 elderly volunteers were recruited from a senior center including 21
  males and 52 females. The age of participants is 69.7±7 years old ranging from 52 to 81".
- **Space.** Boards 1.8 m high enclosed "an area of 5×3.5 m2"; the analysis used "the 2×2 m2
  measurement area in front of the exit". Participants started "in a line of seven" in a
  holding area and "walked through the bottleneck quickly under the premise of safety."
- **Runs.** "The width of the exit b was changed from 0.5 m to 1.8 m". "Due to the limited
  physical strength of the participants, we performed each run only once." Table 1 gives the
  number of pedestrians per run:

  | b (m) | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 | 1.1 | 1.2 | 1.4 | 1.6 | 1.8 |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | N | 65 | 65 | 63 | 44 | 73 | 63 | 55 | 45 | 34 | 35 | 55 |

- **Tracking.** Overhead video, trajectories by PeTrack; "The average height of 163 cm was used
  for data transformation from pixel coordinates to physical coordinates."

## Results (§3)

- **Approach shape** (§3.1). Instead of the arch usually seen at an exit, "the shape of the
  outline of the trajectories show a narrow arrow-like structure". The authors explain that
  "the elderly pedestrians are extremely purposeful. They choose to wait at the back of the
  line to take the shortest route to the exit".
- **Lanes** (§3.2).
  - At 0.5 and 0.6 m, "the width can only accommodate one pedestrian".
  - At 0.7 and 0.8 m, "the passing pedestrians appear on both sides of the exit alternatively",
    the zipper effect, "but these widths still allow only one pedestrian is able to go through
    the exit at the same time."
  - "When b=0.9 and 1.0 m, two pedestrians can pass the exit side by side."
  - The position distribution shows two lanes "for b= 0.8, 0.9, and 1.1 m" and "three lanes
    for b=1.2 and 1.8 m".
- **Time lapse between passages** (§3.2). "the mean value of time lapse decrease with the
  increase of bottleneck width." Against a young group from an earlier study (Kretz), the
  difference "is (in seconds) 0.212±0.015, 0.193±0.030, 0.132±0.020, 0.037±0.034 for b=0.5,
  0.7, 0.8, 1.0 m respectively."
- **Density and speed** (§3.3). "When the width is 0.7 m and 0.9 m, the mean density can reach
  3.4 m-2, which is lower than 5 m-2 of young adults in the previous experiments". "When b≤1.1
  m the speed stabilizes around 0.5 m/s for the limitation of the congestion." "The highest
  local density is beyond 4 m-2 in run of b=0.5 m."
- **Flow against width** (§3.4). Steady-state flow only: "The flow increases linearly with the
  width b. We only fit the data of b<1.2m considering that there are not enough pedestrians in
  the runs of b=1.4 and 1.6 m: J=2.18b-0.30 [s-1]." Against two young data sets, "the elderly
  have lower flow than the young in [4] (Rupprecht), while the difference between the elderly
  in our study and the young in [16] (Kretz) is small, especially at low exit’s widths." [4]
  is Seyfried et al. 2007/2009.
- **Clogs** (§3.4, Table 2). The power-law exponent α of the time-lapse distribution rose with
  width, from 2.66 at 0.5 m to 4.33 at 1.2 m. "It implies that the narrower exits have greater
  possibility of having longer clogs."
- **Waiting** (§3.5). "Two phases with different slopes can be observed for b=0.5, 0.6 and 0.7
  m". "Only the contraction phase can be observed when the width b>0.8 m."

## Defects

- **One run per width, with N from 34 to 73.** [verified] Every width effect rests on a single
  run, and crowd size changes with width. [verified] The authors concede for evacuation time
  that "we cannot exclude the factor of the number of pedestrians." [verified]
- **The young comparison is borrowed.** The young data come from two other laboratories'
  experiments with different set-ups. [verified] The older group's flow is lower than one
  young set and close to the other, so the two young sets differ from each other. [inference]
  So how much of the gap is age is not separated from set-up. [inference]
- **The older group starts at 52.** [verified] Mean 69.7, and 52 of 73 were women. [verified]
- **One height for all.** Positions were scaled with a single mean height of 163 cm, though
  heights ran from 150 to 175 cm. [verified] That adds position error of unknown size to
  headways and densities. [inference]
- **Lane counts disagree within the paper.** §3.2 counts two lanes at 1.1 m from the position
  distribution, but says "When b≥1.1 m, the exit can accommodate three or four pedestrians at
  the same time". The summary says "b=1.1 m and b=1.8 m can accommodate … three and four".
  [verified]
- **A sentence contradicts the results.** §3.4 ends "The blockages and the evacuation time
  increase with the bottleneck’s width", which is the opposite of what Fig. 11 and Table 2
  are said to show. [verified]
- **Summary claims not in the results.** The summary says "The specific flow is higher in
  front of the exit than that in the beginning area", which §3 never reports. [verified]
- **Fit range.** The linear fit uses b < 1.2 m only, and no goodness of fit is given.
  [verified]
