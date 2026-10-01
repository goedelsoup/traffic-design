---
name: "Dufour et al. 2025 — Dense crowd field dataset from the Festival of Lights in Lyon"
description: "Video, GPS, contact and survey data from Place des Terreaux during the 2022 Festival of Lights in Lyon: entry gated to about two-thirds of capacity, more than 4,000 people in the square, 3,833 counted leaving through two streets in about 6.5 minutes, local densities up to 4 ped/m², and speeds at a given density scattered from zero up to an envelope near Weidmann's curve. A data descriptor, not a hypothesis test."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC12043992
    description: Europe PMC full text (PMC12043992), read in full via the fullTextXML endpoint
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12043992/supplementaryFiles
    description: Supplementary Material PDF (MOESM1), 15 pages, read in full
  - kind: url
    value: https://doi.org/10.1038/s41597-025-04732-3
    description: publisher DOI
---

O. Dufour, H.-T. Dang, J. Cordes, R. Korbmacher, M. Chraibi, B. Gaudou, A. Nicolas and
A. Tordeux, "Dense Crowd Dynamics and Pedestrian Trajectories: A Multiscale Field Dataset
from the Festival of Lights in Lyon." *Scientific Data* 12(1) (2025) 718, published online
30 April 2025, corrected 25 June 2025. Authors, title, journal, volume, issue, article number
and date are from Crossref. The main text has no page numbers, so it is cited by section;
the Supplementary Material is cited by section, table and page.

## What was read

The whole article and the whole Supplementary Material. Figures were not seen except as
captions and the text extracted from them. The Zenodo dataset (doi:10.5281/zenodo.13830435)
was not downloaded.

- **Setting.** A "four-evening event (from December 7 to 11 in 2022, mostly from 7 pm to
  11 pm)"; Place des Terreaux "reportedly attended by 150 000" spectators every night
  (Background & Summary). Flows are regulated by suggested routes, "installing barriers and
  safety agents" and "imposing unidirectional flows in many streets" (Background & Summary).
- **Gating and show cycle.** Spectators "typically remain in the square for the duration of
  one show (6 minutes and 30 seconds)"; gatekeepers "ensure the square does not exceed
  approximately two-thirds of its maximum capacity", closing a barrier before each show,
  "leading to a queue ... that can stretch over several blocks"; the number in the square
  "can significantly exceed 4 000" (Supplement §A, p. 1).
- **Egress.** At the end of one show, "the total evacuation time was approximately 6.5
  minutes"; "The maximum outflow exceeded 11 ped/s on Rue Constantine and nearly reached
  10 ped/s on Rue Paul Chenavard. In total, 3833 pedestrians were counted, with 1803 on Rue
  Constantine and 2030 on Rue Paul Chenavard" (Supplement §A, p. 1). Exit widths are not
  given.
- **Density.** "Around 4 000 people on the whole square correspond to a global density below
  one pedestrian per square meter"; local densities "range from nearly 0 ped/m2 to 4 ped/m2"
  (Supplement §§A–B, pp. 1–2). Whole-square snapshot: 4081 initial positions, mean/median
  speed 0.44/0.36 m/s (Supplement Table 1). Central 15 m × 25 m zone: mean density 1.92 and
  1.85 ped/m², mean speed 0.30 and 0.29 m/s (Supplement Table 2). Local densities "underestimate
  the actual densities by at most 9% to 30%" (Technical Validation).
- **Northern edge (TopView).** Nine sequences, 5269 trajectories in total, mean density
  0.37–1.58 ped/m² and mean speed 0.41–0.95 m/s (Supplement Table 3). In TopView_2B density
  rose "from 0.4 to 2.2 ped/m2" while speed fell "from about 1 to 0.3 m/s"; "The reduced
  average speed at low density can be ascribed to static individuals and the presence of
  social groups" (Supplement §C, p. 6). TopView_2D is "an unbalanced (75%:21%) bidirectional
  flow" with lane formation (p. 9).
- **Fundamental diagram.** "Compared to conventional fundamental diagrams ... it exhibits
  much more scatter ... the largest speeds observed at a given density form an envelope curve
  broadly compatible with Weidmann's empirical formula ... many speed data points fall between
  0 m/s and this curve. They correspond to people strolling ... or who are halted"
  (Supplement §D, pp. 8–10), with v0 = 1.34 m/s, γ = 1.9 m⁻², ρmax = 5.4 ped/m² (Fig. S15
  caption).
- **Contacts.** Of 24 student participants told to count collisions (demonstrated "by jostling
  them hard"), 16 returned lists (Methods); reported pushes ranged "from nearly zero to
  approximately 100 throughout the trajectory", clustered at the entrance and exit of the
  square (Supplement §E, p. 11).
- **Qualitative phenomena.** Temporarily static groups of 2 to 8 people that others must go
  around; "serpentine" lines worming through the crowd; pushchairs and bicycles; and
  ambulances, ahead of which "a channel opened in the crowd" (Supplement §F, Tables 4–8,
  pp. 11–14). Social groups were usually two to four people (Supplement §A).

## Defects noticed

- **Dates disagree.** The egress count is dated "December 9, 2022" in the text but "December 10,
  2022" in the Fig. S2 caption; Fig. 1 is dated "December 12, 2022", after the stated
  December 7–11 run; and "December 7 to 11" spans five dates for a "four-evening event".
- **Exit names disagree.** Supplement §A says spectators exit "via Rue Constantine or ... via
  Rue d'Algérie", then counts outflow on Rue Constantine and Rue Paul Chenavard; the GPS route
  ends "on Rue Lanterne" (Methods).
- **TopView_2D counts.** 396 + 109 + 13 + 13 = 531, against "529 pedestrian trajectories"
  (Supplement p. 9).
- **No exit widths**, so the peak outflows cannot be turned into a specific flow per metre.
- **Capacity undefined.** "Two-thirds of its maximum capacity" is stated without the
  capacity or how it was set.
- **Contact counts are self-reported** by trained students with differing judgements of what
  counts as a push, which the authors acknowledge; 16 of 24 returned them.
- **Survey bias.** Stated group sizes include "a significantly higher number of groups with at
  least four members" than direct observation (Fig. S18 caption).
- **One site, one festival edition**; the authors call the flows regular across cycles from
  "visual inspection" only.
