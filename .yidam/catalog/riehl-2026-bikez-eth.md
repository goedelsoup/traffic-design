---
name: "Riehl et al. 2026 — BikeZ-ETH mass-cycling trajectory dataset from a controlled ring experiment"
description: "Up to 22 of 28 cyclists rode a 10–14 m radius ring at ETH Zurich on 6 September 2024, in a 2.5 m lane and then a 3.75 m lane, recorded by drone for about 30 minutes; riders kept to the outer boundary, faster riders passed on the inner side, and speed differences were absorbed laterally. A dataset paper with qualitative findings and no fundamental-diagram values."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC13315591
    description: Europe PMC full text (PMC13315591), read in full via the fullTextXML endpoint
  - kind: url
    value: https://doi.org/10.1038/s41597-026-07247-7
    description: publisher DOI
  - kind: url
    value: https://zenodo.org/records/18098714
    description: the dataset (videos and trajectories); TRAJECTORIES.zip (21 sequence files) downloaded and analysed, the videos not
---

K. Riehl, S. K. El-Baklish, Y.-C. Ni, A. Kouvelas and M. A. Makridis, "BikeZ-ETH – A
Mass-Cycling Trajectory Dataset from a Controlled Experiment." *Scientific Data* 13 (2026)
940, published 23 April 2026. Authors, title, journal, volume, article number and date are
from Crossref. The article has no page numbers; sections and tables are cited instead.

## What was read

The whole article text, tables and figure captions. The figures themselves were not seen.

- **Design.** On "September 06th 2024", near a garage on the Hönggerberg campus, "The number
  of bicycles was varied, and two lane widths were tested"; "The bicycles included regular
  bicycles, e-bikes, and cargo bikes" (Methods, Experimental Setup). Four stages: free flow
  and then stop-and-go in a 2.5 m lane, then both repeated "at a wider lane width" of 3.75 m.
  Riders were added "3 cyclists every minute"; in the stop-and-go stages a helper stopped the
  ring every two minutes for "10 s, 20 s, and 30 s" (Methods). Table 1 gives the track as
  "Circular (10–14 m radius)"; the Technical Validation unwraps it "into a 94-m straight
  roadway". 28 unique cyclists; "around 30 minutes" of drone video at 25 frames a second
  from 50 m (Background; Methods, Optical Trajectory Extraction).
- **Sequences.** Table 4 lists 21 sequences with 6 to 22 riders at a time; 2.5 m sequences
  ran with up to 22 riders and 3.75 m sequences with up to 17. The 29,367 usable frames are
  fewer than 45,000 because drone landings, motor-vehicle crossings and occlusions were cut
  (Data Records). Table 5 gives an example bicycle "1.8" m long and "0.64" m wide.
- **Accuracy.** "more than 98.76% of all observations between −2 and 2 m/s2"; positional
  noise under 10 cm; "over 99% of all observations have Euclidean errors below 0.20 m"
  against manual annotations at 0.5 Hz (Technical Validation).
- **Overtaking.** In free flow "the longitudinal trajectories appear largely parallel",
  indicating "minimal overtaking activity"; when disturbances were introduced "overtaking
  increases". "any potential build-up of longitudinal congestion tends to be 'absorbed'
  laterally: faster cyclists overtake without the need for explicit lane-changing rules"
  (Technical Validation, Fig. 7 text).
- **Lateral position.** "cyclists demonstrate a clear preference for riding closer to the
  outer lane boundary"; "Occasional boundary violations occur, but with low likelihood";
  "This behavioural trend remains consistent across both lane-width configurations and
  participant densities (20 cyclists with a 2.5-m lane width, and 17 cyclists with a 3.75-m
  lane width)" (Technical Validation, Figs. 8–9 text).
- **Speed and position.** "faster cyclists tend to travel closer to the inner boundary (i.e.,
  overtaking from the left), while slower cyclists gravitate toward the outer boundary";
  "speed differences are accommodated laterally rather than resulting in longitudinal
  queuing". A stop "between approximately t ∈ [210, 225] s" in the 3.75 m lane "did not fully saturate the available lateral
  space" but "triggered numerous overtaking manoeuvres" (Fig. 10 text).
- **Other experiments.** Table 1 lists earlier ring experiments at 0.8 m (Hefei, Wuppertal,
  single file) and 3.0 m (Anqing), and a Munich street study at 1.35–2.90 m.
- **Limits, as stated.** "a relatively small sample of 28 participants in a single experiment
  conducted at one location"; helpers, artificial interruptions and a closed loop mean the
  setting "can only partially be considered 'fully naturalistic'" (Usage Notes).

- **Released trajectories** (Zenodo TRAJECTORIES.zip, analysed here). One CSV per sequence,
  with columns Vehicle_ID, Frame_ID, Global_Time, Cartesian_X/Y, Polar_X/Y, v_Vel and
  others. The file-to-width mapping follows Table 3. The analysis kept frames where every
  rider was above 1.5 m/s. Flow is riders ÷ ring length × mean speed, with ring length 2π
  times the mean rider radius, about 84–89 m. Speed at 2.5 m was 3.51 m/s with 6 riders,
  3.67 with 10, 3.45–3.72 with 14, 3.63 with 19 and 3.67 with 22, which is about 3,350
  bicycles an hour at 3.95 m of ring per rider. Speed at 3.75 m was 3.31 with 6, 3.71 with
  9, 3.79 with 12, 3.53 with 16 and 3.49–3.63 with 17, about 2,500–2,630 an hour. In the
  22-rider sequence, the mean speed held about 3.7 m/s from 15 s to 70 s and fell towards 0
  from about 80 s. Table 6 lists "Bikes stop, motorised vehicles cross" from 01:22 in that
  video. Rider radius p5–p95 was 12.26–14.91 m (spread 2.65 m) in the 2.5 m lane and
  11.64–14.97 m (3.32 m) in the 3.75 m lane, with medians 13.83 and 13.81 m.

## Defects noticed

- No numbers are given for any width comparison: no flows, densities, speeds, overtaking
  counts or lateral-position statistics by lane width. The width findings are qualitative,
  read off figures, and come from two sequences, one at each width.
- Width is confounded with order and with rider count: the 3.75 m stages came last, with at
  most 17 riders against up to 22 at 2.5 m (Tables 3, 4).
- Both widths are called "wide" in the stage list ("a wide lane width (2.5 m)", "a wide lane
  width (3.75 m)").
- Table 4 sequence 8 runs from frame 200 to 2800, which is 2,600 frames, but is listed as
  1,675; the column total of 29,367 sums the listed values. Sequence 5 is named "PfART_1X".
- Table 4 places sequences 17 and 18 (Stage 4, 3.75 m stop-and-go) in video file 0010, which
  Table 3 lists as Stage 3 only.
- Table 5 swaps the polar columns. It labels Polar_X "(radius)" and Polar_Y "(angle)", but in
  the data Polar_Y equals the distance from the origin of Cartesian_X/Y and Polar_X equals
  −atan2(Y, X).
- "more than 16,054 bicycle-frame observations" (Background) cannot be right if Table 4
  holds: frames times riders sums to about 486,000.
- The ring is 10–14 m in radius, so riders were always turning; the outer-boundary
  preference may reflect the curve, not the lane edge. The authors attribute a dip near
  θ ≈ π to the track not being a perfect circle, but do not discuss curvature as a cause.
