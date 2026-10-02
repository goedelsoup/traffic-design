---
name: "Farah 2016 — When do drivers abort an overtaking maneuver on two-lane rural roads?"
description: "Driving-simulator study of 100 Israeli drivers: 670 overtakings through the opposing lane, 116 of them aborted; duration of aborted attempts, time-to-collision and following gap on return, and a logistic model of completion on accepted gap, speeds, waiting time, curvature, gender and age. Read in full from the revised TRB submission in the TU Delft repository."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: http://resolver.tudelft.nl/uuid:cc9469e0-a921-464e-898e-d793bfd949e8
    description: TU Delft repository; revised TRB 2016 Annual Meeting paper (submitted 17 July 2015), as read
  - kind: url
    value: https://doi.org/10.3141/2602-03
    description: publisher DOI of the published article, not read
---

H. Farah, "When Do Drivers Abort an Overtaking Maneuver on Two-Lane Rural Roads?"
*Transportation Research Record* 2602(1) (2016) 16–25. Details from Crossref. The version read
is the revised conference submission, "Paper revised from original submittal"; the published
article could not be fetched from the publisher. Page references below are to the
submission's section headings.

## What was read

The whole submission.

- **Apparatus (Experiment Design).** "a low-cost fixed-base, interactive driving simulator
  with a 60° horizontal and 40° vertical display". Two-lane segments of 7.5 km, level, no
  intersections, posted limit 80 km/h, daytime and good weather. Opposing gaps were drawn
  between 5.0 and 31.0 s (Table 1). The data came from an earlier gap-acceptance experiment.
- **Participants.** "100 drivers (64 males, 36 females) with an age ranging between 22 and
  70 years old", recruited at the Technion; each drove 4 of 16 scenarios.
- **Definitions.** An aborted overtaking is one where "the driver is completely in the
  opposite lane but do not succeed to overtake the front impeding vehicle and decides to abort
  the maneuver". "Aborted overtaking maneuvers that ended in a crash were excluded from the
  dataset."
- **Frequency (Results).** "The data base resulted in 670 overtaking maneuvers in which 116
  were aborted (17.3%)." Field studies cited give 0.8% to 7.0%, rising with flow.
- **Aborted attempts.** "almost 85% of the aborted overtaking maneuvers were less or equal to
  a duration of 9 seconds, with an average of 5.11 seconds, and a standard deviation of 2.84
  seconds." On return, "in about more than 50% of the aborted overtaking maneuvers the
  time-to-collision was less than 3 seconds". For the following gap to the vehicle overtaken,
  "About half of the observations are less than 1 second." "during the 400 scenario runs, 10
  crashes occurred as a result of failed overtaking attempts."
- **Initial conditions (Table 2).** Accepted gap: completed mean 31.01 s, median 27.32 s;
  aborted mean 25.78 s, median 22.25 s. Kolmogorov–Smirnov tests: desired speed p = 0.009,
  following gap p < 0.001, overtaking gap p < 0.001, curvature p = 0.028; overtaking speed
  p = 0.114, waiting time p = 0.070.
- **Model (Table 3).** Logit of completion: overtaking gap 0.037 per s (p < 0.0001); lead
  truck 0.566 (p = 0.0569); front-vehicle speed −0.0970 per m/s (p < 0.0001); cumulative
  waiting time 0.00317 per s (p = 0.034); curvature −141.90 per 1/m (p = 0.047); desired
  speed 0.059 per m/s (p = 0.0026); male 0.628 (p = 0.009); age 25–45 0.078 (p = 0.044).
- **Author's reading.** Drivers "tend to complete the overtaking maneuvers (even if they need
  to take higher risks) whenever their cumulative waiting times are higher, which can
  indicate on higher levels of impatience." "about 40% of the observed aborted overtaking
  maneuvers had time-to-collisions greater than 5 seconds and up till 15 seconds."

## Defects noticed

- **Where drivers abort is stated two ways.** Results: "most drivers abort overtaking
  maneuvers when they are at an abreast position with the front vehicle, and up to about 50
  meters ahead". Discussion: "Most drivers who aborted the overtaking maneuvers did so before
  reaching the abreast position".
- **A non-significant term is called significant.** The lead-truck coefficient has p =
  0.0569, yet "The front vehicle types was also found to significantly affect the probability
  to complete". The abstract lists it among significant effects.
- **Flying against accelerative is called a significant difference** (22% against 13% of
  manoeuvres) though no test is reported and the text itself urges care.
- **Crashes excluded.** The ten failed overtakings that ended in a crash were dropped from the
  aborted set, which removes the worst outcomes from the risk measures.
- **Simulator abort rate far above the field.** 17.3% against 0.8–7.0%; the author names a
  truncated gap range, simulator risk-taking and a different driver population.
- **Age dummies are small and odd.** Coefficients of 0.069 and 0.078 for age bands, beside
  0.628 for gender, suggest a coding the paper does not explain.
- **Single country, low-cost simulator, daytime only.** Speed and distance judgement on a
  projected screen is the author's own named limitation.
