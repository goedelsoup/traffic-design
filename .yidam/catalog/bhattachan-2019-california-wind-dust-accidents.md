---
name: "Bhattachan et al. 2019 — wind and dust in California traffic accidents"
description: "California Highway Patrol collision records 2006–2016 for three desert counties, matched to the nearest airport weather station and MODIS dust optical depth: 708 collisions coded for wind, whose fatality share (2.40%) was about double that of other weather-coded collisions (0.94%), and 62% of which fell on days with minimum visibility under 5 km against 40% of other accident-days."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC7007095
    description: full text, Europe PMC (PMC7007095), CC BY-NC-ND 4.0
  - kind: url
    value: https://doi.org/10.1029/2019GH000212
    description: DOI
---

A. Bhattachan, G. S. Okin, J. Zhang, S. Vimal and D. P. Lettenmaier, "Characterizing the Role
of Wind and Dust in Traffic Accidents in California." *GeoHealth* 3(10) (2019) 328–336.
Bibliographic details from Crossref. Licence CC BY-NC-ND 4.0.

## What was read

The whole article through Europe PMC's full-text XML: §§1–5. Figures 1–5 and the supporting
information were not read beyond what the text reports.

- **Data, §2.1.** Collisions from the CHP's records "for years 2006–2016", with "flags for
  weather conditions such as rain, fog, wind, and snow"; the wind code is "G". Three counties
  (San Bernardino, Riverside, Imperial) "account for about 13% of the total accidents in the
  state". Locations were geocoded from the nearest intersection. The record has "a code for
  wind but not for reduced visibility due to dust" (Abstract).
- **Weather, §2.2.** Each accident was matched to the closest ASOS station, taking "the daily
  maximum wind speed (WSmax) and minimum visibility (VSBYmin)".
- **Threshold, §2.4.** "We chose 6 m/s as the critical threshold wind velocity as it conforms
  to a wind speed needed to initiate wind erosion and emit dust from the surface".
- **Counts, §3.** Totals of "283,964, 246,262, and 13,245" accidents, "of which 328 (0.12%) in
  San Bernardino, 316 (0.13%) in Riverside, and 64 (0.50%) in Imperial were wind related".
  "the percentage of people who died in wind‐related accidents is about double the deaths in
  accidents that were caused by weather other than wind (2.40% vs. 0.94%)." "368 people were
  injured and 17 died during wind‐related accidents."
- **Season, §3.** "29% of the wind‐related accidents (204 out of 708) took place during the
  dust season (March–May".
- **Wind and visibility, §3.** "the majority (58%) of G‐coded accidents occur when WSmax ≥ 6
  m/s and VSBYmin ≤ 5 km." Median WSmax "6.0 vs. 9.7 m/s"; median VSBYmin "6.4 vs. 4 km".
  "Six not G‐coded accident‐days (~2%) had median VSBYmin < 2 km, whereas nearly 28 (~11%)
  G‐coded accidents at the closest station had VSBYmin < 2 km."
- **Satellite dust, §3.** "95% of the G‐coded accidents occurred when DODmax = 0", and the
  distributions "are not statistically distinguishable (KS p value = 0.51".
- **Interpretation, §4.** G‐coded accidents "could be caused by high wind (blowing vehicles
  off the road or into other vehicles, or tipping vehicles over) or low visibility due to
  wind‐generated dust." "This suggests that the CHP‐applied wind label (G) is picking up
  times when the accident is, in fact, caused by reduced visibility due to blowing dust."
  "we caution that DOD does not measure what a driver experiences".

## Defects noticed

- **Dust is inferred, not recorded.** No collision is coded for dust; the dust share among
  wind-coded collisions is inferred from the nearest station's daily minimum visibility,
  which may be far from the crash and hours from it.
- **Unequal comparison groups.** Wind-coded collisions taken at their nearest station are set
  against a regional median over 14 stations for all accident-days.
- **Deaths per collision, called a percentage of people.** 17 deaths over 708 wind-coded
  collisions is 2.40%, and 368 injured over 708 is the stated 52%, so the "percentage of
  people" is per collision. The 0.94% for other weather does not quite reproduce from the
  totals given (647 deaths over 67,867 collisions is 0.95%). The doubling rests on 17 deaths.
- **The satellite test failed.** The dust optical depth distributions did not differ (p =
  0.51), yet the discussion proposes it for highway advisories.
- **Large likelihood ratios from small counts.** The "900% increase" for DOD > 0.2 rests on 18
  collisions.
