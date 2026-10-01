---
name: "Al Bargi et al. 2023 — Modelling the utilization rates of pedestrian crosswalks"
description: "Video counts at twelve zebra crossings in Malaysian cities, with a stepwise linear regression of the share of crossing pedestrians who used the zebra: guardrailing, road width and lane count each went with a higher share; the per-site shares are given only in a figure."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10480594/fullTextXML
    description: full text XML from Europe PMC, read in full including Tables 1 and 2; CC BY 4.0
  - kind: url
    value: https://doi.org/10.1016/j.heliyon.2023.e19310
    description: publisher DOI
---

W. A. Al Bargi, B. D. Daniel, N. A. Khalifa, M. M. Rohani, Q. Hussain and R. B. Hamdan,
"Modelling the utilization rates of pedestrian crosswalks." *Heliyon* 9(9), e19310, 2023.
PMC10480594. Authors, title, journal, volume, issue, article number and DOI are from Crossref.
Licence CC BY 4.0.

## What was read

The whole article, from the Europe PMC full-text XML, including Tables 1 and 2. Figures 2–5,
which hold the per-site utilization rates and the fitted curves, are images and were not read.

- Abstract: "450 samples were collected from 12 locations, covering school, public building,
  residential and business areas to examine the utilization rate of the zebra crossing by
  pedestrians."
- §4: "Videotaping was employed to observe the zebra crossing utilization by pedestrians."
- §5: pedestrians were excluded if waiting for a bus, walking along the roadside, or "those
  who were done crossing from a distance higher than 50 m".
- §6: the rate "was calculated as the total number of pedestrians who used the zebra crossing
  divided by the total number of pedestrians crossing the road during a period of time
  given/recorded." Guardrail and pelican signal are coded 1 for no and 2 for yes.
- Table 2 (stepwise regression, dependent variable the rate in %): constant 19.651; guardrail
  B 6.85 (p 0.037); width B 3.398 (p 0.002); number of lanes B 3.233 (p 0.045). "R2 = 0.937,
  F (3,5) = 24.721". Pelican signal and length were not retained.
- §6.1: "each meter increase in the Width of a zebra crossing (width of the road) will
  increase the zebra crossing utilization rate by 3.4%." The authors read this as "the wider
  the road, the riskier it is to cross without zebra crossings".
- §6.1, means used for the plots: "Guardrail = 1.22, Width = 11.023, number of lanes = 2.44".
- §8 recommends more guardrails where pedestrian activity is high.

## Defects noticed

- The per-site utilization rates appear only in Figure 2. The text names the top three and
  bottom three sites but gives no number, so the level of crosswalk use is not recoverable
  from the text.
- F(3,5) implies nine observations, not twelve sites or 450 pedestrians. The text does not say
  what the unit of analysis was or why three are missing.
- "Width" is defined two ways. Table 1 calls it the crosswalk's width; §6 and §6.1 call it the
  width of the road, and Table 1 also defines "Length" as the road's width. Which measure B =
  3.398 belongs to is unclear.
- With nine or so observations and five candidate predictors chosen stepwise, R² = 0.937 is
  likely an overfit. Lanes and road width are also likely to be correlated, though the VIFs
  given are below 2.
- The coefficients are in percentage points but reported as "%".
- The regression is cross-sectional. It cannot say whether installing a guardrail would raise
  use, or whether guardrails were installed where use was already high.
- No traffic volume, speed or distance to pedestrians' destinations was recorded, though §2.1
  names all of these as known influences.
