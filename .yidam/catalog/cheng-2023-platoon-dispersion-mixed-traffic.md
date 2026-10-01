---
name: "Cheng & Chen 2023 — Platoon dispersion model in the mixed traffic environment"
description: "Robertson's platoon dispersion model recalibrated on a four-lane Kunming street where bicycles and other non-motor vehicles made up 33–67% of each platoon: the fitted dispersion and travel-time factors depart from the TRANSYT defaults, are most affected near a 50% non-motor share, and the recalibrated model predicts downstream arrivals with about 6% less error."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10624907/fullTextXML
    description: full text XML from Europe PMC, read in full including Tables 1–2; CC BY 4.0
  - kind: url
    value: https://doi.org/10.1038/s41598-023-45539-9
    description: publisher DOI
---

W. Cheng and Y. Chen, "Platoon dispersion model in the mixed traffic environment."
*Scientific Reports* 13, 18985, 2023. PMC10624907. Authors, title, journal, volume, article
number and DOI are from Crossref. Licence CC BY 4.0.

## What was read

The whole article, from the Europe PMC full-text XML, including Tables 1–2 and Eqs. (1)–(9).
Figures 2–10 are images and were not read.

- Introduction: platoons released by a signal are "continuously elongated in the process of
  driving downstream", because of "the differences of driving behaviors and operating
  conditions in the fleet". The authors say Robertson's model is used in TRANSYT-7F, SCOOT, SATURN and TRAFLO.
- Robertson model, Eqs. (1)–(2): downstream flow q′(t) = F·q(t−T) + (1−F)·q′(t−1), with
  F = 1/(1 + α·β·Ta) and lag T = β·Ta. "β is a fixed value of 0.8 and α is one of three values
  of 0.25, 0.35 or 0.5" in the TRANSYT-7F user guide.
- Data collection: one link of Zitai Road, Kunming, "bidirectional 4 lanes", with no bus stop,
  near "neighborhoods and schools". Travel times were taken by licence-plate matching on
  video. The non-motor share in each platoon ran "from 33.33 to 66.70%".
- Eqs. (6)–(8): cubic fits of α, β and F on the non-motor share. α peaks at 0.4096 at a share
  of 46.31%; β bottoms at 0.7158 at 47.26%; F bottoms at 0.0781 at 50.96%.
- Table 1, three validation scenarios of 420 vehicles each: non-motor shares 44.72, 56.35 and
  65.00%; α 0.3940, 0.3435 and 0.2474; β 0.7173, 0.7447 and 0.8014; mean travel time Ta 39.42,
  40.51 and 41.39 s.
- Table 2, normalised mean square error, recalibrated model against Robertson defaults:
  0.5973 against 0.6289; 0.8511 against 0.8734; 0.5630 against 0.6008. Improvement 8.83%,
  2.55% and 6.29%.
- Results: "when the proportion of non-motor vehicles is high. The flow distribution of
  downstream arrival shows a bimodal feature".
- Conclusions: calibrated α fluctuates "between 0.25 and 0.4", and β "between 0.7 and 0.8".

## Defects noticed

- One link in one city, and three validation scenarios. The improvement in error is 2.6–8.8%,
  with no test of whether it exceeds chance.
- No platoon in the data had a non-motor share below 33%, so the fits say nothing about
  ordinary motor traffic, and the TRANSYT defaults are never tested where they were meant to
  apply.
- "Non-motor vehicle" is not defined. Whether it covers e-bikes, which move at speeds close
  to cars in city traffic, is not said.
- The text's explanation runs two ways. It says that with few non-motor vehicles "the speed
  difference between vehicles is large, resulting in high dispersion … so the value of α is
  small". In Robertson's formula a larger α means more dispersion. The authors' reading of
  α appears reversed, which leaves their account of why dispersion peaks near 50% unclear.
- The bimodal downstream arrivals are read from Figure 10, which is an image and was not
  read.
- Figure 9 is captioned "The normalized mean square error of the two models", but the text
  describes it as a plot of flow against travel time.
- The Conclusions' summary of the trends ("α will continue to increase, but when the
  proportion is close to 50%, it will begin to decrease") agrees with Eq. (6). The claim that
  "the trend of β is inversely proportional to α" is a description of opposite trends, not a
  proportionality.
