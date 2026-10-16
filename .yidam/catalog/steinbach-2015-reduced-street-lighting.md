---
name: "Steinbach et al. 2015 — The effect of reduced street lighting on road casualties and crime in England and Wales: controlled interrupted time series analysis"
description: "Road-segment panel analysis of night-time STATS19 collisions, 2000–2013, in 62 English and Welsh local authorities that supplied the location and date of every street lighting change; conditional Poisson rate ratios for switch off, part-night lighting, dimming and white light, adjusted for day-time collisions on the same roads (the LANTERNS project)."
type: paper
obtained: true
retrieved: 2026-10-15
ttl_days: 1825
location:
  - kind: identifier
    value: doi:10.1136/jech-2015-206012
    description: "Journal of Epidemiology and Community Health 2015, 69(11), 1118–1124"
  - kind: identifier
    value: pmc:PMC4680141
    description: "Open-access full text (CC BY-NC 4.0), read in full from Europe PMC; the web appendices and figures were not read"
---

R. Steinbach, C. Perkins, L. Tompson, S. Johnson, B. Armstrong, J. Green, C. Grundy,
P. Wilkinson and P. Edwards, "The effect of reduced street lighting on road casualties and
crime in England and Wales: controlled interrupted time series analysis", *Journal of
Epidemiology and Community Health* 69 (2015) 1118–1124. Cited by section, since the copy read
has no page numbers.

## What was read

- **Exposure, Methods.** Councils supplied "the geographic location of each street lighting
  column, the change to lighting (eg, part-night lighting), and the date the change was
  introduced". Columns were linked to Ordnance Survey road segments, and each segment was
  classed by month, January 2000 to December 2013, by which of the four changes it had.
- **Outcome, Methods.** STATS19 collisions classed night-time if between sunset and sunrise,
  snapped to the nearest road segment of the recorded type, dropped if more than 50 m away.
- **Model, Methods.** Conditional Poisson on monthly counts per segment, so anything fixed on
  a road drops out; year and month terms; day-time counts on the same segments with a
  day/night indicator, the night/day ratio of changes being "the most robust estimate";
  fitted by region and pooled by fixed-effects meta-analysis. One model held all four changes
  together "to avoid mutual confounding".
- **Sample, Results.** 62 of 174 authorities supplied usable data; 30 had part-night
  lighting, 5 switch off, 40 dimming and 52 white light. By December 2013 part-night covered
  12,101 km of road (5% of their total), switch off 946 km (0.4%). Of 161,049 night-time
  collisions in 2000–2013, 5,670 (4%) were on roads that had part-night lighting by the end
  and 1,202 (0.7%) on roads with switch off.
- **Collisions, Results.** Day-adjusted night-time rate ratios: switch off 0.97 (95% CI 0.82
  to 1.15), part-night lighting 0.95 (0.84 to 1.07), dimming 1.00 (0.91 to 1.10), white light
  1.01 (0.93 to 1.09). In London alone, white light 1.30 (1.03 to 1.65). Fatal or serious
  collisions showed "no evidence for associations with any lighting intervention" (figures in
  web appendix 2, not read).
- **Discussion.** The intervals are "sufficiently narrow to exclude changes in collisions" of
  the size of the 32% reduction systematic reviews give for added lighting. Switch-off
  estimates "are imprecise ... and so should be treated with caution".

## Defects noticed

- **Pedestrians are not separated.** All road users are pooled; no pedestrian-only estimate is
  given.
- **Night is sunset to sunrise.** Part-night lights are usually off only from about midnight,
  so most "night" collisions on a part-night road happened while its lights were still on.
  The 0.95 is diluted towards no effect by that share, which the paper does not give.
- **Self-selected councils.** 62 of 174 supplied data; the authors note councils expecting
  harm may have declined.
- **No exposure.** Night traffic and walking on the changed roads are not measured; fewer
  trips could hide a higher risk per trip, a point the authors raise.
- **Fixed effects across regions.** Regional estimates were pooled without allowing for
  differences between them.
