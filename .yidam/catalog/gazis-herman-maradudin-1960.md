---
name: Gazis, Herman & Maradudin 1960
description: The Problem of the Amber Signal Light in Traffic Flow — origin of the dilemma-zone analysis; read in full from a third-party scan.
type: paper
obtained: true
retrieved: 2026-09-30
location:
  - kind: url
    value: https://doi.org/10.1287/opre.8.1.112
    description: Operations Research 8(1), 112–132 (INFORMS returned 403)
  - kind: url
    value: https://pmc.ncbi.nlm.nih.gov/articles/PMC4279884/
    description: a 2014 paper whose reference 10 confirms the bibliographic details (read)
  - kind: url
    value: https://redlightrobber.com/red/links_pdf/The-Problem-of-the-Amber-Signal-Light-in-Traffic-Flow.pdf
    description: 21-page scan of the published paper on a red-light-camera advocacy site — not an author or publisher copy, and whether it is authorized is unknown (read)
---

D. Gazis, R. Herman and A. Maradudin, "The Problem of the Amber Signal Light in Traffic Flow."
*Operations Research* 8(1): 112–132, 1960. The authors were at the General Motors Research
Laboratories.

**Provenance.** INFORMS returned 403, and OpenAlex and Unpaywall list the paper as closed
access. The copy read is a scan hosted by a third party. Its text matches the citation and the
journal's pagination, but it is not a publisher copy. Anyone relying on it should check it
against the journal.

**What was read:** the whole scan. Equations were checked against the page images, because
the OCR is garbled.
- **Kinematics.** A car at speed v₀ is at distance x from the intersection when the amber
  begins. It decelerates at a₂ after a delay δ₂, or accelerates at a₁ after a delay δ₁. w is
  the intersection's effective width, L the car's length and τ the amber's duration.
  - p.114, stopping is possible if (x − v₀δ₂) ≥ v₀²/2a₂ (eq. 1). Clearing is possible if
    (x + w + L − v₀δ₁) ≤ v₀(τ − δ₁) + ½a₁(τ − δ₁)² (eq. 2).
  - With a maximum deceleration a₂*, the critical stopping distance is x_c = v₀δ₂ + v₀²/2a₂*
    (eq. 4).
  - p.115: x₀ = v₀τ − (w + L) (eq. 7) is "the maximum distance the car can be from the
    intersection at the start of the amber phase and still clear the intersection without
    acceleration during the amber phase."
  - p.118: τ_min = δ₂ + ½v₀/a₂* + (w + L)/v₀ (eq. 9).
  - p.120: the absolute minimum over speed is δ₂ + √(2W/a₂*) with W = w + L (eq. 13).
  - p.121: "the region x₀<x<x_c… will be referred to as the 'dilemma zone.'"
- **Observations.**
  - Location: intersections within about fifteen miles of the GM Technical Center (Detroit
    area), with some in the Washington DC area and Los Angeles.
  - The mean brake-reaction delay was 1.14 s.
  - p.130: "out of approximately 70 intersections studied, only one had an amber phase long
    enough to prevent an appreciable dilemma zone."
  - Also p.130: "in none of the observed cases did there appear to be any distinct possibility
    of an accident. However, the fact remains that an average of eleven out of every thousand
    cars were very much in the middle of the intersection when the red signal started".
- **p.131.** Traffic engineers believe "that as many drivers, if not more, will go through the
  red light when the amber phase is too long, as will do so if it is too short". The authors
  disagree.
