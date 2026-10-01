---
name: Pouw et al. 2024 — High-statistics pedestrian dynamics on stairways and their probabilistic fundamental diagrams
description: "About 3 million trajectories on a 3.2 m staircase at Eindhoven Central Station: free-stream ascending and descending speed distributions, nearest-neighbour spacing, and density-dependent speed distributions up to about 1.5 ped/m²; arXiv v2 read, pp.1–20."
type: paper
obtained: true
retrieved: 2026-09-30
location:
  - kind: url
    value: https://arxiv.org/pdf/2307.15609
    description: arXiv preprint 2307.15609v2, 12 January 2024, 26 pages, as read
  - kind: url
    value: https://doi.org/10.1016/j.trc.2023.104468
    description: published version, from Crossref (not read); the preprint was read instead
---

C. A. S. Pouw, A. Corbetta, A. Gabbana, C. van der Laan and F. Toschi, "High-statistics
pedestrian dynamics on stairways and their probabilistic fundamental diagrams."
*Transportation Research Part C: Emerging Technologies* 159: 104468, February 2024. Authors
and title are from the preprint's title page. Journal, volume, article number and date are
from Crossref. The text read is the arXiv preprint, v2 of 12 January 2024; whether it differs
from the published version is not known.

**What was read:**
- **Setup** (pp.4–5): each tread has "rise ℎ = 167 mm and run 𝑟 = 290 mm"; "The observed
  staircase has a relatively narrow width of 𝑤stairs = 3.2 m. This makes it a notorious
  bottleneck". The station was used by "46k travelers per day" over the campaign, "dimmed by
  the COVID pandemics as shown by the 77k daily users reported for the year 2019."
- **Escalator choice** (p.11): "fraction of people choosing the escalator over the staircase
  is 0.72, which becomes 0.86 when considering only the subset of people going upstairs, and
  0.58 when considering only people going downstairs."
- **Density** (p.11): each pedestrian's personal space is "a circular region with radius
  𝑅 = 0.75 m", and density is the number of people divided by the union of these areas.
  The authors note this choice puts well-separated pedestrians "at the interface between level
  A (free-flow) and B" (p.19).
- **Free-stream speeds** (p.12): "⟨𝑣⟩𝑠𝑡𝑎𝑖𝑟𝑠↑ ≈ 0.63 m/s, with ⟨𝑣⟩𝑠𝑡𝑎𝑖𝑟𝑠↓ ≈ 0.73 m/s for the
  downstream direction". "average speed values are significantly higher than the modal ones,
  with respectively mode(𝑣)𝑠𝑡𝑎𝑖𝑟𝑠↑ ≈ 0.48 m/s and mode(𝑣)𝑠𝑡𝑎𝑖𝑟𝑠↓ ≈ 0.58 m/s". On the
  platform, "the modal value (mode(𝑣)platform ≈ 1.23 m/s) is significantly higher than the
  average (⟨𝑣⟩platform ≈ 1.02 m/s)". Descending Gaussian mixture: "𝜙𝑠 = 0.35, 𝜇𝑠 = 0.58 𝜎𝑠 =
  0.1, 𝜙𝑓 = 0.65 𝜇𝑓 = 0.8, 𝜎𝑓 = 0.27".
- **Spacing** (p.15): "as the density increases, the average distance approaches a limiting
  value ⟨𝑑𝑛𝑛⟩ ≈ 0.6 m. Note that two threads of the staircase measure 0.6 m." In diluted
  conditions, "closest neighbors have maximum probability to be located along the sides (𝑑𝑠𝑖𝑑𝑒
  ≈ 0.9 m), conversely plenty of headway (𝑑ℎ𝑒𝑎𝑑𝑤𝑎𝑦 > 2.5 m) is left in frontal direction"
  (p.16).
- **Speed and spacing** (p.16, Fig. 9 and Eqs. 18–19): with the nearest neighbour to the side,
  "𝑣 ≈ 0.75 m/s" for any lateral distance. With the nearest neighbour ahead or behind, the
  Figure 9 caption fits "for ⟨𝑑𝑛𝑛⟩ > 1.5 m a constant, 𝑣(⟨𝑑𝑛𝑛⟩) = 0.75 m/s" and a linear fit
  below, given in Eq. (19) as "0.16 ⋅ ⟨𝑑𝑛𝑛⟩ + 0.5" for "⟨𝑑𝑛𝑛⟩ < 1.5 m". Ascending and
  descending are pooled here. The running text on p.16 says the 0.75 m/s "holds only for
  ⟨𝑑𝑛𝑛⟩ < 1.5 m, and decreases otherwise", which contradicts the caption, Eq. (19) and the
  conclusions ("starts to diminish as the person in front gets closer than approximately 2𝑅",
  p.20); the caption and equation are followed here.
- **Probabilistic fundamental diagram** (pp.17–19, Figs. 10–11, Eqs. 22–24): for descent,
  slow walkers keep "an average value of ≈ 0.6 m/s, almost independent with respect to the
  local density", while fast walkers decrease "starting from a free-flow value of ≈ 1.0 m/s
  which converges to 𝜇𝑠𝑙𝑜𝑤 for larger values of the local density". With equal weights, the
  descending fit is "𝜇𝑓 = 0.33𝜌² − 1.02𝜌 + 1.39, 𝜎𝑓 = −0.11𝜌 + 0.29; 𝜇𝑠 = −0.08𝜌 + 0.67, 𝜎𝑠 =
  −0.06𝜌 + 0.14" (Eq. 23) and the ascending fit "𝜇𝑓 = 0.18𝜌² − 0.55𝜌 + 1.02, 𝜎𝑓 = −0.14𝜌 + 0.35;
  𝜇𝑠 = 0.01𝜌 + 0.48, 𝜎𝑠 = −0.02𝜌 + 0.10" (Eq. 24), with ρ in ped/m² and speeds in m/s. Fig. 11
  shows densities 0.56 to 1.43 ped/m².
- **Conclusions** (pp.19–20): "Due to its real-life nature the dataset is limited to crowd
  densities not exceeding 1.5 ped/m²." "we rarely observe configurations with density values
  larger than 1.5 ped/m², at variance with data from lab experiments and evacuation drills."
  "at probability 1%, 5%, and 10%, we expect flux reductions of 50%, 35%, and 30%,
  respectively." The authors plan to study "the formation of queues at the top of escalators
  and staircase".

Not read: pp.21–26 (the detector training appendix and references), beyond the validation
range of Table 2 (p.8), which tests the detector up to 1.55 ped/m².
