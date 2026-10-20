---
name: "Xie, Yang, Ishak, Zhai & Yan 2024 — Factors Influencing Pedestrian Decisions to Cross Mid-Block and Potential Countermeasures (VTRC 25-R6)"
description: "Field counts of 1,150 pedestrians at 35 mid-block sites in Hampton Roads, Virginia, and a stated-preference survey of 540 Virginia residents choosing between the nearest crosswalk and a mid-block crossing, modelled with a multigroup structural equation model whose intercept was then moved to fit the field share. Read in full from the VTRC PDF."
type: report
obtained: true
retrieved: 2026-10-20
location:
  - kind: url
    value: https://vtrc.virginia.gov/media/vtrc/vtrc-pdf/vtrc-pdf/25-R6.pdf
    description: "the VTRC PDF as read, 79 pages (sha256 9792bd82…)"
---

Kun Xie, Hong Yang, Sherif Ishak, Guocong Zhai and Zizheng Yan, *Factors Influencing
Pedestrian Decisions to Cross Mid-Block and Potential Countermeasures*. Final Report
FHWA/VTRC 25-R6, Virginia Transportation Research Council, for the Virginia Department of
Transportation and FHWA, November 2024. Old Dominion University. Details are from the
documentation page. Page numbers below are the printed ones.

## What was read

- **Field sites** (pp. 4–5): arterials and collectors in Hampton Roads with pedestrian
  generators, at "300 ft or more to the nearest crosswalk", "preferably over 600 ft in urban
  contexts and over 1000 ft in suburban contexts". Crash corridors were given priority. An
  observer counted each pedestrian by hand for six hours per site, 2 pm–8 pm from
  24 November 2022 to 31 March 2023 and 4 pm–10 pm otherwise.
- **Field result** (p. 18): of 1,150 pedestrians, 720 crossed, and "the proportion of mid-block
  crossing was 45.97% (i.e., 331/720)". Alone 51.66% (233/451), in groups 36.43% (98/269).
  Mid-block crossing was 54.19% by day and 52.38% at night. Mean hourly crossing demand was
  3.5 (p. 19). Per-site shares and per-site distances to the crosswalk are not given.
- **Survey design** (pp. 5–7; Table B1, p. 46): eight scenario variables, including
  "distance to the nearest crosswalk (three levels)". Table B1 gives the levels as 80, 160 and
  240 ft. There were 19 scenarios from a fractional factorial design, and each respondent saw 8.
  Each scenario showed the expected travel time of both options. Walking time used 4.4 ft/s on
  the sidewalk and 4.7 ft/s crossing, from NCHRP Report 312. Delay at the crosswalk was half the
  pedestrian red interval at a signal, or 10 s at stop control. Delay mid-block followed
  NCHRP 312 with a yield rate of 0.4.
- **Survey result** (p. 20): 540 residents aged 18 or over, 223–232 responses per scenario.
  By day the mid-block share ran "from 11.30% to 33.48%" across scenarios, at night 13.84% to
  32.33%. The mean was 20.52% by day and 20.28% at night. Only seven respondents were 65 or
  over (p. 21).
- **Choice model** (Table 7, p. 27): a multigroup SEM with equal regressions, estimated by
  WLSMV. Mid-block crossing rises with "Travel time difference (min)", estimate 0.22 (SE 0.04).
  That difference is "the travel time of crossing at the intersection crosswalk minus the
  travel time of crossing at the mid-block location". The model holds no separate distance
  term, so distance acts only through travel time. Other terms: safety awareness −0.31, delay
  tolerance −0.46, safety message −0.11, vehicles per hour per lane in thousands −0.53, lanes
  in both directions −0.05, male 0.16. Thresholds were 0.65 by day and 0.67 at night.
- **Validation** (Table 8, p. 28): "only the intercept of the utility function" was adjusted,
  raising utility by 0.75. Unadjusted, the model gave 25% mid-block by day and 26% at night;
  adjusted, 52% and 53%.
- **One site** (Figure 17 and Table 11, pp. 30–31): at site 24, 245.5 ft to the nearest
  crosswalk with 53.5 s of signal delay, the tool estimates 71% mid-block by day after a further
  local calibration of 0.35. It estimates 64% with the crosswalk 100 ft nearer and 58% with it
  200 ft nearer. Taking 40 s off the signal delay gives 65%, and all three measures together
  give 48%.

## Defects noticed

- **The distances do not overlap.** The survey offered crosswalks 80–240 ft away. The field
  sites were chosen at 300 ft or more. The intercept that brings the model to the field share
  was fitted where no surveyed distance lies.
- **Distance has no term of its own.** It enters through walking time at a fixed speed. So
  the model cannot show whether walking an extra 100 ft weighs more or less than waiting the
  same time.
- **What people said and what they did differ by about half.** Respondents chose the crosswalk
  in about four scenarios of five. Pedestrians in the field crossed mid-block nearly half the
  time, at sites farther from a crosswalk.
- **Site 24 does not fit.** The input table gives it 245.5 ft to the nearest crosswalk, below
  the 300 ft the site rules required.
- **No per-site field data.** No distance–share relation can be read from what pedestrians did.
- **One region, afternoons and evenings.** Ages were judged by eye in the field. The survey
  left out those under 18 and had few respondents over 65.
- **The model's link is not stated.** The text calls it a sigmoid. WLSMV on a binary choice is
  usually a probit. The table's coefficients are on the model's own latent scale.
