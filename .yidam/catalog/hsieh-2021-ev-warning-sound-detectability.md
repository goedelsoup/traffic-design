---
name: "Hsieh et al. 2021 — Pedestrians' auditory detectability of electric vehicle warning sounds"
description: "Thirty young adults, seated with their backs to a loudspeaker on an outdoor sports ground, listened for a synthesized electric-vehicle warning sound at the Chinese regulatory minimum levels (46 and 51 dBA) against recorded traffic noise at 50, 60 and 70 dBA, from 2 to 10 m: they detected it less than 20% of the time under every condition, low and middle frequencies were masked by louder noise, and a high-frequency sound was not."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8431739/fullTextXML
    description: full text XML from Europe PMC, read in full including Tables 1–2; CC BY 4.0
  - kind: url
    value: https://doi.org/10.3390/ijerph18179290
    description: publisher DOI
---

M.-C. Hsieh, H.-J. Chen, M.-L. Tong and C.-W. Yan, "Effect of Environmental Noise, Distance and
Warning Sound on Pedestrians' Auditory Detectability of Electric Vehicles." *International
Journal of Environmental Research and Public Health* 18(17), 9290, 2021. PMC8431739. Authors,
title, journal, volume, issue, article number and DOI are from Crossref. Licence CC BY 4.0.

## What was read

The whole article, from the Europe PMC full-text XML, including Tables 1–2 and Eqs. (1)–(6).
Tables 3–5 did not come through cleanly in the XML; only the 50% row of Table 3 could be read.
Figures 1–12 are images and were not read.

- §2.1: "30 participants (9 females and 21 males, ages: 18–24 years, M = 20, SD = 4.59)", all
  university students.
- §2.2: the masking noise was traffic recorded at an eight-lane junction in Shanghai, 9:00–9:15
  on a sunny morning in the peak period, and replayed at 50, 60 and 70 dBA.
- §2.4: "When the vehicle speed exceeds 10 and 20 km/h, the SPL of the warning sound must not
  be lower than the minimum levels of 46 and 51 dBA, respectively, as specified in GB/T
  37153-2018." The sound was played from 2, 4, 6, 8 and 10 m.
- §2.5: participants sat "with their back facing the source of the warning sound". Noise ran
  for 3 s, then the warning sound with it for 7 s, and the participant said whether they had
  heard it.
- §3.1: "the detection rate at 51 dBA (11.26%) was significantly higher than that at 46 dBA
  (6.96%)". Detection under noise at 70 and 60 dBA was 6.78% and 7.56%, against 13% at 50 dBA.
  Distance had no significant effect (Table 1, p = 0.170).
- §3.1: for the middle-frequency sound, detection fell from 14.33% with noise at 50 dBA to 3% at
  70 dBA; for the low-frequency sound, from 12.33% to 4%. Noise made no significant difference
  for the high-frequency sound.
- §4.3: "The detection rate was low, being less than 20%, under all experimental conditions".
  The authors put the 50% threshold for the high-frequency sound "between 57 dBA (2 m) and 64
  dBA (10 m)", and for the middle and low frequencies "greater than 70 dBA and even exceeded
  100 dBA".
- §4.4: hearing loss with age falls especially on high frequencies, and older pedestrians were
  not tested. Only detection was measured, "Participant response time after hearing the warning
  sound was not included".

## Defects noticed

- The "vehicle" was a stationary loudspeaker playing a synthetic tone. There were no tyres,
  no motion, no Doppler shift and no approach.
- Where the 46 and 51 dBA were measured is not stated: at the speaker, or at the listener.
  Distance made no significant difference over 2–10 m, which fits a level set at the listener
  better than one set at the source. Which was done, the paper does not say.
- The age range "18–24" in §2.1 becomes "18–28 years" in §4.4. A standard deviation of 4.59
  is hard to square with a mean of 20 and a range of 18–24.
- The logistic-regression "precision" of 89–92% sits beside detection rates below 20%. A model
  that always predicts no detection would score about as well, so the figure says little.
- The text reads odds ratios as rates. It says "when the distance increased by 1 m, the
  detection rate increased by 0.864 times", which is the exponentiated coefficient.
- The high-frequency fit has a positive noise coefficient (+0.005), so louder noise
  slightly raises predicted detection. The authors read this as the high-frequency sound
  being "unaffected by environmental noise".
- Participants were primed with a 10 s sample and told to listen. Pedestrians in the street
  are not listening for anything, so real detection could be lower still.
