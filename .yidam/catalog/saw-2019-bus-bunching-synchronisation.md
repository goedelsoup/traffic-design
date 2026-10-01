---
name: Saw et al. 2019 — Bus bunching as a synchronisation phenomenon
description: "Theory of buses on a loop as coupled self-oscillators, with simulations and GPS position data from the Nanyang Technological University campus shuttle (Blue route, 12 stops) over 16–20 April 2018. Read in full from the arXiv v2 PDF."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/1812.00609v2
    description: arXiv v2 (26 April 2019), PDF as read
  - kind: url
    value: https://doi.org/10.1038/s41598-019-43310-7
    description: publisher DOI, Scientific Reports 9, 6887
---

V.-L. Saw, N. N. Chung, W. L. Quek, Y. E. I. Pang and L. Y. Chew, "Bus bunching as a
synchronisation phenomenon." *Scientific Reports* 9 (2019) 6887. Authors, title, journal,
volume, article number and date (3 May 2019) are from Crossref; the arXiv v2 preprint was
read, not the journal version.

**What was read:**
- **Model** (§II): stoppage at a stop is proportional to the headway behind the bus ahead,
  "τij = kj ∆tij", where kj is the passenger arrival rate over the loading rate. "Buses bunch
  in two ways: 1) frequency detuning; 2) phase locking." With detuning, "a fast bus catches a
  slow one, overtakes, then escapes"; with strong coupling at high demand, phase locking gives
  "sustained bunching".
- **Critical coupling** (§II, Table I): for 12 stops and natural loop frequencies in
  0.93–1.39 mHz, kc is 0.028 for 2 buses, 0.045 for 3, 0.091 for 6 and 0.108 for 7.
- **Site** (§IV): "There are M = 12 bus stops along a loop within our campus", "usually served
  by 3 − 4 buses (1 − 2 during off-peak hours), with 7 − 8 buses over busy periods (weekdays
  8.30 − 10.30am)". Loops took "an average of 12 − 18 minutes to complete a loop without
  stoppages". "4 − 5 buses bunching together being a ubiquitous sight in NTU."
- **Data resolution** (§IV): positions "are only updated once in approximately every 10
  seconds".
- **Measured coupling** (§IV): "k = 0.024 ± 0.004 for the first graph, k = 0.018 ± 0.007 for
  the second", "and k = 0.065 ± 0.017 for the third". The first is 2 buses at 9.32–10.33 pm on
  16 April, the second 3 buses at 4–5 pm over five days, the third 6 to 7 buses at 9–10 am.
- **Reading** (§IV): the 6–7 bus morning case "is in the busy phase", its k "much higher than
  k = kc (2) = 0.028, indicating the presence of clusters of phase-locked buses".
- **Identical buses** (§V): for buses with identical speeds, the critical value is
  N τmin / T (Eq. 4, typeset over several lines in the PDF), τmin being the least stoppage; with N = 5, T = 15 minutes and τmin = 5 seconds, "kc0 (5) = 0.028".
  "Unlike with frequency detuning, bunched buses with identical ω stay bunched."
- **Remedy proposed** (§V): "buses can be kept staggered by a system of periodic driving
  forces", that is, central signals that entrain them.

## Defects noticed

- **One loop, one week.** The empirical test is a single campus shuttle route over five
  weekdays, with buses that may overtake one another.
- **Selected series.** The busy-phase fit uses "a selection of 10 time series", chosen as
  those with the highest demand, because overtaking broke the loop averages.
- **Coarse timing.** With positions every 10 s, each stoppage carries an intercept of about
  +10 s that the authors attribute to waiting to rejoin traffic.
