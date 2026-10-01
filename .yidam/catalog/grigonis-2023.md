---
name: Grigonis et al. 2023 — VISSIM simulation of exclusive pedestrian phases with and without diagonal crossing at small signalised intersections
description: "Baltic J Road Bridge Eng 18(4):65–89; 117 VISSIM runs on three idealised four-leg intersections (1+1, 2+2, 3+2 lanes), 300–900 pedestrians/h and 800–4800 vehicles/h, comparing concurrent phasing with exclusive pedestrian phases with and without diagonals. Read in full from the journal PDF."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://bjrbe-journals.rtu.lv/bjrbe/article/download/bjrbe.2023-18.619/630
    description: Journal PDF (read in full; CC BY 4.0)
  - kind: url
    value: https://doi.org/10.7250/bjrbe.2023-18.619
    description: DOI
---

Grigonis, V., Kondratovič, V., Palevičius, V., Juozevičiūtė, D., Karpavičius, T., & Smirnovs,
J. (2023). Performance analysis of one-level signalized urban intersections with exclusive
pedestrian phases and diagonal crossings. *The Baltic Journal of Road and Bridge Engineering*
18(4), 65–89. Bibliographic details from Crossref.

**What it reports (verified):**
- Method (Building and evaluating the model): PTV VISSIM "with predefined settings" and
  "default VISSIM parameters for the V structure". Three options: I, concurrent phasing;
  II, exclusive pedestrian phase without diagonals; III, exclusive phase with diagonals.
  Fixed 120 s cycle, walking speed 1.2 m/s for clearance, turning split 25% left, 25% right,
  50% straight, pedestrian demand equal in all directions. Signal plans: Option I gives
  pedestrians 51 s green and 3 s flashing green per phase; Options II and III give 5 s green
  and 3 s flashing green, then 5 s (II) or 13 s (III) red before vehicles start.
- Results: "in almost all simulated cases, travel time per road user is lowest" under
  Option I. Option II "results in almost a one-third longer P travel time" than Option III.
  With low vehicle flows ("up to 800 V/hour for a 1+1 traffic lane intersection; up to 1600
  V/hour for a 2+2 traffic lane intersection; up to 2400 V/hour for a 3+2 lane
  intersection"), "the difference in the time losses between the three intersection
  management options (especially I and III) is rather small". With more vehicles, Option II
  beats Option III on total time loss.
- Conclusion 6: with high vehicle flows ("≥1600 V/hour for a 1+1 ... ≥ 2400 V/hour for a
  2+2 ... ≥ 3200 V/hour for a 3+2"), "Option II might be considered".
- Second-hand (Introduction), not read: Toronto's 2008 scramble raised vehicle delay from
  15.6 s to 37.6 s at peak, at an intersection with about 50,000 pedestrians and 36,000
  vehicles a day (Bissessar & Tonder, n.d.); two Calgary scrambles went from 17.8 to 31.2 s
  and 12.8 to 27.3 s; Denver removed diagonal crossings in 2011, when fewer than 10% of
  pedestrians used them; Bechtel et al. 2004 found the diagonal cut walking distance by 13%
  on average; Vaziri 1998 recommended at least 1,000 pedestrians/h for four hours a day and at
  most 2,000 vehicles/h.

**Defects and limits:**
- Idealised simulation with default parameters; no field calibration or validation, and
  pedestrian red-light crossing is not reported as modelled.
- No safety measure; it compares time losses only.
- Most results are shown only as bar charts, not tables.
- The text mislabels options: it recommends "Option II control (exclusive P phase with
  diagonal crossing)", but the diagonal option is III.
- Thresholds conflict: Results put the 2+2 case in favour of Option III at "≥ 900 P/hour and a
  V volume of around 1600 V/hour"; Conclusion 4 says "≥900 P/hour and ≥≥2400 V/hour".
- Table 1 lists "30–900 P" for the 2+2 model where the others say 300–900.
- Not read: Bissessar & Tonder; Kattan et al. 2009; Bechtel et al. 2003/2004; Vaziri 1998;
  Tu & Sano 2014; Zhang & Su 2018; Mahmud & Magalotti 2018 (a Wayback copy was truncated);
  Juozevičiūtė & Grigonis 2022.
