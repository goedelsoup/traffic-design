---
name: "Hu, Zheng, Chen & Sun 2023 — Processing, assessing, and enhancing the Waymo autonomous vehicle open dataset for driving behavior research"
description: "Car-following pairs extracted from Waymo's perception data in San Francisco, Phoenix and Mountain View, mostly off freeways, with signal and stop-sign events excluded; Table IX gives IDM T, s0, a and b by leader–follower type, v0 left out; read in full from the NSF public-access copy."
type: paper
obtained: true
retrieved: 2026-10-18
location:
  - kind: identifier
    value: doi:10.1109/TITS.2023.3258145
    description: published version, IEEE Transactions on Intelligent Transportation Systems 24(6):6711–6724 (2023); not fetched
  - kind: url
    value: https://par.nsf.gov/biblio/10492724
    description: NSF Public Access Repository accepted manuscript, read in full; Table IX read from the page image
---

X. Hu, Z. Zheng, D. Chen and J. Sun, "Processing, assessing, and enhancing the Waymo autonomous
vehicle open dataset for driving behavior research." *IEEE Transactions on Intelligent
Transportation Systems* 24(6): 6711–6724, 2023.

## What was read

The whole accepted manuscript.

- **The data.** Waymo test vehicles in "San Francisco, Phoenix, and" Mountain View. "Only 0.7%
  segments are in rainy days and only 3.5% segments were on freeways". Lane changing, "and
  traffic signals or stops signs has been excluded". Segments last up to 20 s, at 10 Hz.
- **Table IX, IDM fits by pair type.** For a human driver following a human driver, the mean
  parameters, with the number of pairs in brackets:

  | T (s) | s0 (m) | a (m/s²) | b (m/s²) |
  |---|---|---|---|
  | 1.17 (317) | 3.28 (304) | 1.84 (271) | 1.29 (250) |

  The 1,032 human pairs shrink per parameter because results at a search bound are removed, and
  so is each parameter's result from pairs whose driving regimes cannot show it: s0 from pairs
  without a stop, a from pairs without acceleration, and so on.
- **v0.** Each parameter "is analyzed separately, where v0 is excluded since it might be
  influenced by the road speed limits".

## Defects noticed

- **The roads are not described by speed limit or type** beyond the freeway share. "Urban" here
  means not freeway, with signals and stops cut out, so the stop-and-go at a light is absent.
- **Short segments.** At 20 s, few segments can show free acceleration or an approach, which is
  when a and b are observable. The regime screen discards those that cannot, so a and b rest on
  the 271 and 250 pairs that remain.
- **The data cannot be redistributed.** The upstream Waymo licence is non-commercial and
  restricts sharing, so these pairs are not refitted here.
