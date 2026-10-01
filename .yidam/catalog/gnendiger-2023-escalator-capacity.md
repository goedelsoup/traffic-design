---
name: "Gnendiger, Chraibi and Tordeux 2023 — Come together: A unified description of the escalator capacity"
description: "Simulation study of passengers boarding a congested escalator, deriving a capacity formula in which a time gap between entering passengers bends the speed–capacity line, checked against nine published maximum observed flows; read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9987794/fullTextXML
    description: Europe PMC full text (PMC9987794), CC BY 4.0, as read
  - kind: url
    value: https://doi.org/10.1371/journal.pone.0282599
    description: publisher DOI
---

C. Gnendiger, M. Chraibi and A. Tordeux, "Come together: A unified description of the
escalator capacity." *PLOS ONE* 18(3) (2023) e0282599, published online 6 March 2023.
Authors, title, journal, volume, issue, article number and date are from Crossref.

**What was read:**
- **Table 1**: maximum observed upward flows on 1 m wide escalators from nine earlier
  studies, 1.70–1.80 persons/s at 0.50 m/s, 2.25 at 0.61 m/s, 2.47–2.57 at 0.65 m/s, 1.98
  at 0.72 m/s and 2.03–2.25 at 0.75 m/s, over count intervals of 10 to 60 s.
- **Model** (Simulation of escalators): JuPedSim with the collision-free speed model; agents
  0.4 m across with desired speed 1.3 ± 0.26 m/s; a single time-gap parameter T; widths 0.6
  and 1.0 m; incoming flow kept above capacity so a queue stands at the entrance. Table 2
  gives the EN 115-1:2017 minimum horizontal flight lengths: 0.8 m up to 0.50 m/s, 1.2 m up
  to 0.65 m/s, 1.6 m up to 0.75 m/s.
- **Eq (16)**: capacity ≃ O₀(w)·v/(d_step + T·v), with O₀ = 2 persons per step at w = 1.0 m,
  1 at 0.6 m, and d_step = 0.4 m. The term T·v is called a "reaction distance": the escalator
  moves on while each passenger waits for space to enter. As v grows the capacity is bounded
  by O₀/T (Eq 17). The fit to the simulations is within one per cent.
- **Comparison with field data** (Escalator capacity; Fig 9): T = 0.15 s is the smallest gap
  that puts all Table 1 flows under the curve; at 0.5 m/s, T = 0.2 s suffices; T = 0.35 s is
  "too long" for several observed flows. At 0.5 m/s the capacity reduction against T = 0
  "amounts up to 27%".
- **Conclusions**: "walking on escalators as well as other 'escalator etiquette' is beyond
  the scope of this work"; a speed-dependent T is only sketched in S1 Appendix.

**Defects noticed:**
- T is fitted, not measured. A larger T gives a lower capacity, so requiring every observed
  flow to lie under the curve caps T from above: at 0.65 m/s, Eq (16) gives 2.61 persons/s
  with T = 0.15 s but 2.45 with T = 0.20 s, below the observed 2.57. The paper nonetheless
  calls 0.15 s the "minimum value" and deduces "a minimum human reaction time". Calling T a
  reaction time rests on the range matching values from social psychology, not on
  observation of boarding.
- Agents only stand; walkers on the escalator, which raise or lower flow, are excluded by
  design.
- The Table 1 flows come from count intervals of 10 to 60 s, so they are short-interval
  peaks, not sustained capacities, and they are compared with a steady-state capacity.
- All field data are for 1 m width; the 0.6 m results are unvalidated.
- S1 Appendix was not read.
