---
name: "Hallmark et al. 2015 — Crash modification factors for dynamic speed feedback signs on rural curves"
description: "A full Bayes before-after study of 22 dynamic speed feedback signs on rural two-lane curves in seven US states, with 29 control curves: crash modification factors of 0.93 to 0.95 across four crash groupings, with standard errors of 0.01 to 0.02."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: http://www.scirp.org/journal/PaperDownload.aspx?paperID=53051
    description: publisher PDF (CC BY 4.0), read in full
  - kind: url
    value: https://doi.org/10.4236/jtts.2015.51002
    description: publisher DOI
---

S. L. Hallmark, Y. Qiu, N. Hawkins and O. Smadi, "Crash Modification Factors for Dynamic Speed
Feedback Signs on Rural Curves." *Journal of Transportation Technologies* 5(1) (2015) 9–23.
Authors, title, journal, volume, issue, pages and year are from Crossref. The licence is
CC BY 4.0, per Crossref and the title page.

## What was read

The whole paper: §1 (background and literature), §2 (site and sign selection), §3 (method),
Tables 1–6, the Conclusions and the reference list. Figures 1 and 2 (photographs of the two
signs) were seen only as captions.

- **The device, §1.3.** A DSFS consists of "a speed measuring device, which may be loop
  detectors or radar, and a message sign that displays feedback to those drivers who exceed a
  predetermined speed threshold." Its stated advantage is that it is "set to activate only when
  drivers are exceeding a set speed threshold which targets only problem drivers."
- **Sites, §2.1.** Candidate curves were those "with the largest number of crashes" in each of
  seven states (Arizona, Florida, Iowa, Ohio, Oregon, Texas, Washington), checked in the field
  for a speeding problem, "defined as mean or 85th percentile that was 5 or more mph over the
  posted or advisory speed". Of 51 viable sites, signs went to 22 chosen at random within each
  state; "The remaining 29 sites served as control sites". Tangent speeds were 50 to 75 mph;
  crashes averaged 1.9 a year per site (range 0.7 to 5.2).
- **Signs, §2.3.** Two types: one displayed the curve warning sign (W1-2), the other "YOUR SPEED
  XX". Both were "dark (not illuminated)" or "blank" for drivers at or below the site's 50th
  percentile speed measured before installation. Drivers 20 mph or more over the limit got
  "SPEED LIMIT XX" instead, "to avoid having drivers use the sign to test their speed".
- **Installation, §2.4.** One sign per site, visible in one direction only, chosen as the
  direction with most speed-related crashes, which "In all cases ... turned out to be the
  direction in which vehicles were traversing the outside of the curve." The sign stood at the
  point of curvature. Installation ran from July 2008 to April 2010.
- **Method, §3.** Quarterly crash counts, with the installation quarter and quarters when the
  sign was not working excluded. Up to four years before and three after. A full Bayes
  zero-inflated Poisson model with AADT (400 to 8,400 vpd), section length, posted-minus-advisory
  speed difference, curve type, season and year. 624 control and 492 treatment observations. A
  fatal-crash model was attempted, but "there were not sufficient data".
- **Table 6, CMFs.**

  | Crashes | Direction | Observed | Estimated | CMF (SE) | 95% CI |
  |---|---|---|---|---|---|
  | Total | Both | 52.1 | 54.6 | 0.95 (0.01) | 0.93, 0.97 |
  | Total | Toward sign / outside of curve | 32.5 | 34.8 | 0.93 (0.02) | 0.89, 0.97 |
  | Single-vehicle | Both | 38.6 | 40.7 | 0.95 (0.01) | 0.93, 0.97 |
  | Single-vehicle | Toward sign / outside of curve | 22.3 | 23.4 | 0.95 (0.02) | 0.91, 0.99 |

- **Conclusions, §5.** "crashes were 5% to 7% lower after installation of the sign depending on
  type and direction of crash. No difference was noted between sign type." The speed results
  are in a separate report (ref. 53) and are described here only as "significant reductions in
  speed ... sustained for the most part over the two-year analysis period." Signs cost
  "approximately $10,000 per sign installed".
- **Literature, §1.3, as reported by the authors.** Single-site or two-site speed studies, for
  example: −2.6 mph for passenger vehicles at an Interstate 5 curve in Oregon; 85th percentile
  reductions of 3.3 and 3.5 mph at two Bellevue urban curves; mean reductions of 2.1 to 6.9 mph
  at three vehicle-activated curve signs in England (TRL548). A Wisconsin study found the sign
  "most effective 1200 to 1400 feet upstream of the sign" and that "the impact began to wane 300
  to 500 feet past the DSFS."

## Defects noticed

- **The standard errors look far too small.** Equation (2) includes Var(ΣY), the variance of the
  observed after-period count. For a Poisson count of about 52, that term alone gives an SE of
  about 0.95 × √(1/52.1) ≈ 0.13, against the 0.01 reported. So the stated intervals, and the
  claim that every CMF is statistically significant, are not supported by the counts shown.
  This is the reader's arithmetic, not the authors'.
- **Observed crashes are fractional** (52.1, 32.5, 38.6, 22.3), which is not explained.
- **The no-difference claim lacks a shown test.** "No difference was noted between sign type"
  is stated with no estimate or test; sign type does not appear in any of Tables 2–5.
- **Speed is outside this paper.** It reports no speed data from its own sites. The speed
  results are in an unpublished draft final report (ref. 53).
- **Site selection.** Treatment curves were chosen from the highest-crash candidates. The full
  Bayes model is offered to handle regression to the mean, but its controls came from the same
  pool, and the counts per site are small.
- **Tangent speed range.** §2.1 gives tangent speeds of "50 to 75 mph"; Table 1 gives the
  posted speed limit as "50 to 65".
- **Small slips.** The equation (1) legend says "intersection i" for a curve site; a criterion
  in §2.2 reads "Metal l applicable Manual on Uniform Traffic Control Devices".
