---
name: "Alamoudi and Alarifi (2026) — Evidence-based roadside clear-zone design for mitigating run-off-road and rollover crashes on rural highways in Saudi Arabia"
description: "A logistic regression on 127 in-depth investigated multi-fatality crashes (2020–2022) separating run-off-road crashes from other crash types, plus sixteen AnalyzerPro vehicle simulations of a 20° roadside departure varying vehicle, speed, embankment height, slope and soil compaction. Clear-zone width was not a retained predictor and was not varied in the simulation table, although the abstract reports a clear-zone widening result. PLOS One, CC BY, read in full."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://doi.org/10.1371/journal.pone.0357284
    description: publisher DOI
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13581012/fullTextXML
    description: Europe PMC full-text XML, as read
---

Turki A. Alamoudi and Saif A. Alarifi, "Evidence-based roadside clear-zone design for mitigating
run-off-road and rollover crashes on rural highways in Saudi Arabia." *PLOS One* 21(9) (2026)
e0357284, published 16 September 2026. Authors, title, journal, volume, issue and date are from
Crossref; the article number is from the XML. Licensed CC BY 4.0.

## What was read

The whole article from the Europe PMC XML, with the published review history. The figures were
not seen; their captions and the text describing them were read.

- **Data.** "127 in-depth investigations of multi-fatality crashes, each involving more than two
  fatalities", investigated on site by the National Road Safety Centre; "the dataset represents
  the most severe end of the crash severity spectrum" (Data collection and preparation).
- **The roadsides.** "clear‑zone widths average 9.62 m but range substantially across sites"
  (Data collection and preparation); Table 3 gives a range of 0 to 40 m, median 8. Posted limits
  "span 30–140 km/h".
- **The model.** The outcome is "run‑off‑road crash (1) versus other crashes (0)". "38 crashes
  (29.7%) were classified as run-off-road crashes (coded as 1), while the remaining 90 crashes
  (70.3%) represented other crash types" (Methodology). Rollover "was not uniformly documented"
  and "could not be reliably modelled" (Data collection and preparation).
- **Final model (Table 4, step 3).** Posted speed B 0.018, p 0.027, Exp(B) 1.019; Vehicle Type
  B −0.648, p 0.000, Exp(B) 0.523; slope (V:H ≥ 1:4) B 1.004, p 0.054, Exp(B) 2.730. Slope is
  called "only marginally significant". "The Area Under the Curve (AUC) is approximately 0.76"
  (Analyses and results). Clear-zone width is not among the retained variables.
- **Simulations.** Sixteen scenarios vary vehicle (a large SUV and a private car), road type,
  speed (100, 140 km/h), "Height of Road from Clear Zone (m): 1, 3", "Slope Gradient (1:x): 2.5,
  10", and the compaction of embankment and clear zone; "Angle of Departure: 20 o" and "Load: Full
  Load" are fixed. In Table 5 every "Loose" scenario ends in "Rollover" and every "Compacted" one
  in "No Rollover" (Kinematic simulation of run-off crashes).
- **Text on slope.** "Vehicles traversing steeper slopes (e.g., 1:2.5) exhibited a markedly
  higher propensity for rollover compared to those encountering more gradual inclines (e.g.,
  1:10)" (Kinematic simulation of run-off crashes).
- **Scope, by the authors.** "The findings of this study are primarily applicable to high-speed,
  multi-lane divided rural highways with posted speed limits between 100 and 140 km/h"; the
  findings "should not be interpreted as definitive evidence of causality" (Conclusion).

## Defects and cautions

- **A clear-zone result the body does not contain.** The abstract says the simulations "varied
  clear-zone width (3–7 m)" and that "Widening the clear zone from 3 m to 7 m reduced rollover
  probability by approximately 45%". Table 5 varies no clear-zone width, reports no probability,
  and records only rollover or no rollover. The 45% figure is not used.
- **Slope against the table.** In Table 5 the 1:2.5 and 1:10 scenarios give identical outcomes
  for matched compaction, so the simulations show no slope effect. Slope also co-varies with
  height (3 m with 1:2.5, 1 m with 1:10). The slope claim rests on the regression, at p = 0.054.
- **Compaction perfectly confounded.** Embankment and clear-zone compaction are always set
  together, so their separate effects cannot be told apart.
- **Counts.** 38 plus 90 is 128, against 127 crashes; the review history also says 128. Table 3
  gives a minimum of 1 fatality, against "more than two fatalities" per crash. That arithmetic
  and comparison are done here, not in the paper.
- **The outcome is crash type among fatal crashes.** The model separates run-off-road from other
  multi-fatality crashes; it does not estimate how often run-offs happen or how severe they are.
  Vehicle Type is entered as one ordinal code from passenger car (1) to truck (5).
- **The abstract's odds ratio is from step 1.** It gives Vehicle Type OR 0.56; the final step
  gives 0.523.
