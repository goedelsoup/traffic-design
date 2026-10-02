---
name: "Weibull et al. 2026 — false warnings and modality for in-car emergency vehicle alerts"
description: "Driving-simulator study, 80 drivers on a three-lane highway, each given three in-car Emergency Vehicle Approaching alerts about 18 s before an ambulance or police car passed, one of them false: auditory alerts cost the emergency vehicle 3.37 s of delay against 5.41 s for visual ones, and a false alert first raised the delay at the next true alert from 1.58 s to 8.45 s."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC13385634
    description: Europe PMC full text (PMC13385634), read in full via the fullTextXML endpoint
  - kind: url
    value: https://doi.org/10.1177/00187208261436744
    description: publisher DOI
---

K. Weibull, M. Brudvik Norell, B. Thorslund and B. Lidestam, "Exploring False Warnings and
Modalities for Emergency Vehicle Alerts and Their Impact on Driver Behavior." *Human Factors*
68(9) (2026) 1230–1241. Authors, title, journal, volume, issue, pages and year are from
Crossref. The licence is CC BY 4.0, per the full text. Funded by the Swedish Transport
Administration.

## What was read

The whole article: Abstract, Introduction, Method, Results, Discussion with limitations,
Conclusion and Key Points. Figures 1–3 were not read beyond their captions and what the text
reports.

- **Why in-car alerts, Introduction.** "As modern vehicles become increasingly soundproof, the
  effectiveness of today’s sirens decrease (Weibull et al., 2023a)." EVA "is an in-car warning
  system that encourages drivers to move over, providing additional time to do so in a safe
  manner."
- **Sample, Method.** "Out of 88 recruited participants, six were excluded due to technical
  issues, and two participants withdrew from the experiment due to simulator sickness, leaving
  a final sample of 80 (20 women, 60 men)." Ages 19 to 85, mean 53; "15% had hearing
  impairments."
- **Apparatus and scenario, Method.** "A fixed-based simulator with three screens was used".
  "The driving scenario took place on a simulated three-lane highway with traffic consisting of
  cars, vans, and trucks, primarily in the two rightmost lanes to encourage participants to use
  the left lane." Drivers held 120 km/h on cruise control; "The ambulance was driving at 165
  km/h".
- **Alerts, Method.** Both alerts carried the same message, "Warning! Emergency Vehicle.
  Please Make Way", and "were presented approximately 18 seconds before the emergency vehicle
  passed and continued until it was alongside the driver." The visual alert was white and blue
  in the instrument cluster and was not meant to be optimal but to match the voice "in terms of
  urgency, credibility, and clarity." The 18 s came from surveys of 309 participants:
  "drivers prefer to be alerted 15–20 seconds before the emergency vehicle is expected to catch
  up with them".
- **Design, Method.** Four groups: auditory or visual, crossed with true–false–true (TFT) or
  false–true–true (FTT). "In the case of a false warning, the EVA warning was presented for 18
  seconds and then disappeared without the emergency vehicle showing up."
- **Measure, Results.** "The delay was thus zero if the participant moved over in time so that
  the emergency vehicle could maintain its preferred speed." "A total of eight out of 160 event
  measurements were excluded" as outliers.
- **Modality, Results.** Auditory "(M = 3.37 s, SE = 0.59 s)" against visual "(M = 5.41 s,
  SE = 0.63 s), F(1,68) = 5.61, p = .02".
- **Order, Results.** "the TFT group (M = 2.58 s, SE = 0.60 s) had a shorter delay time than
  the FTT group (M = 6.20 s, SE = 0.62 s)", "F(1,68) = 17.68, p < .001".
- **Event, Results.** First against second true interaction, 5.01 s against 3.78 s, "F(1,68)
  = 2.38, p = .13".
- **Event × order, Results.** At the first true event, TFT "(M = 1.58 s, SE = 0.76 s)"
  against FTT "(M = 8.45 s, SE = 0.79 s)"; FTT's second true interaction "(M = 3.95 s, SE =
  0.90 s)".
- **Discussion.** "one potential issue with auditory warnings is the risk of the driver not
  hearing the alert. This could, for instance, be due to noisy passengers in the car or
  hearing impairments." Limitation: "each participant contributed to only three delay
  measurements." The participants "were not told about the reliance of the EVA system."

## Defects noticed

- **Simulator only.** A fixed-base simulator, one road type (a straight three-lane highway),
  one emergency-vehicle speed and one alert lead time. Nothing here measures drivers on real
  roads, nor a siren heard without an in-car alert.
- **Error degrees of freedom.** Every test reports F(1,68). Four between-groups cells from 80
  drivers would leave 76; 68 implies about 72 drivers in the analysis, so the eight excluded
  measurements seem to have removed eight drivers from the repeated-measures ANOVA. This is
  not stated. [inference]
- **Group sizes.** Twenty per cell is implied by 80 across four groups but is not reported,
  nor how the eight exclusions fell across cells.
- **Inconsistent value.** TFT's first true event is "M = 1.58 s" in one sentence and "M =
  1.57 s" in the next.
- **Event timing.** The simulation is "28-minute" in the Procedure, a "30-minute drive" in the
  Abstract, and its events come "After driving for 11 minutes" and "After an additional 8 and
  16 minutes", which does not fix whether the third event is at 27 or 35 minutes.
- **Measure.** The authors say their delay measure was less sensitive than the "move over
  time" of their earlier study, so the null Event effect may be a measurement choice.
- **Opinion questionnaire.** A post-drive survey is described but its results are not
  reported.
- **Sample.** 60 men and 20 women; the effect of age is left to future research.
- **Deployment.** EVA alerts are a prototype; the article reports no deployment in traffic.
