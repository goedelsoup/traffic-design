---
name: Islam et al. 2023 — signal timing and vehicle near misses (Scientific Reports)
description: Scientific Reports 13:9065; post-encroachment time from one hour of drone video at one Florida intersection, modelled against signal state; pp.1–4, 7 and 10 read.
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.nature.com/articles/s41598-023-36106-3.pdf
    description: publisher PDF, open access (pp.1–4, 7, 10 of 11 read)
---

Z. Islam, M. Abdel-Aty, A. Goswamy, A. Abdelraouf and O. Zheng, "Effect of signal timing on
vehicles' near misses at intersections." *Scientific Reports* 13, 9065, 2023.
doi:10.1038/s41598-023-36106-3.

**What was read:** pp.1–4, 7 and 10.
- **Data** (p.2). Trajectories "were extracted from a video recorded on a weekday between 5:40
  PM and 6:40 PM (afternoon peak)"; "A total of 4871 vehicles passed through the intersection
  during that period of time". This is one intersection, from UAV video.
- **Site** (p.2). Trajectories come from the CitySim drone dataset at 30 frames per second:
  "the University@Alafaya intersection … a signalized intersection between Alafaya Trail (9
  lanes) and University Boulevard (9 lanes)". No city or state is given. Only "PET values under
  5 s were recorded" (p.3).
- **PET.** "Low PET indicates that the lagging vehicle is following too closely which can
  result in a rear end crash" (p.1). As the signal "turns from yellow to red, the PET even
  lowers to 0.8 s as drivers try to clear the intersection" (p.4).
- **Signal variable** (p.7). "the signal times are modelled as a countdown timer. For example,
  a yellow time of 4 s means that the signal state is currently yellow and has 4 s remaining."
  The variable is time left in the current yellow, not the yellow's set duration.
- **Inconsistent direction.**
  - Abstract (p.1): "yellow time and red clearance time is positively related to PETs".
  - p.10: "yellow time and red clearance time are negatively related with PET".
  - p.7: "The lower the yellow time, the lower the PET", which agrees with the abstract.
  - The abstract's claim that a 1 s longer yellow improves PET by 10% rests on the countdown
    variable.
