---
name: "Anderson 2013 — Subways, Strikes, and Slowdowns: The Impacts of Public Transit on Traffic Congestion (NBER Working Paper 18757)"
description: "Regression discontinuity estimate of what the 35-day 2003 Los Angeles transit strike did to weekday peak freeway delay, flow and occupancy, from PeMS loop detectors, with placebo tests on neighbouring counties and the following year; the NBER working paper, read in full."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: identifier
    value: doi:10.3386/w18757
    description: NBER Working Paper 18757, February 2013 (Crossref type report)
  - kind: url
    value: https://www.nber.org/system/files/working_papers/w18757/w18757.pdf
    description: NBER PDF, 47 pages, as read
---

M. L. Anderson, *Subways, Strikes, and Slowdowns: The Impacts of Public Transit on Traffic
Congestion*. NBER Working Paper 18757, National Bureau of Economic Research, February 2013.
Details from the title page and Crossref. The peer-reviewed version is M. L. Anderson,
*American Economic Review* 104(9), 2763–2796, September 2014 (10.1257/aer.104.9.2763), per
Crossref; it was not read, and its estimates may differ from the working paper's. The working
paper's cover states it has "not been peer-reviewed".

## What was read

The whole paper. Page numbers are the printed ones (PDF page minus 2); the abstract is on an
unnumbered page.

- **Headline (Abstract).** "Estimating a regression discontinuity design, we find that average
  highway delay increases 47% when transit service ceases."
- **The strike (pp. 11–12).** The MTA ran "one subway line (the Red Line), two light rail lines
  (the Blue and Green Lines), and dozens of bus lines", with average weekday boardings of
  "200,000 on all three rail lines and 1.1 million on all bus lines". Mechanics struck "on
  October 14"; "MTA drivers, clerks, and supervisors honored the mechanics’ picket line,
  shutting down the entire system". "The strike continued until November 18, at which point
  service was gradually resumed over the following week". "Private automobiles account for
  over 98% of passenger miles traveled in the Los Angeles metropolitan area." "Ramp meters
  regulate traffic flows at most freeway entrances".
- **Data (pp. 12–13).** Caltrans PeMS loop detectors, hourly flow and speed; "The average
  spacing between loop detectors is 0.6 miles". Delay in minutes per mile against 60 mph free
  flow. Peak hours "from 7 a.m. to 10 a.m., and the evening peak from 2 p.m. to 8 p.m."
  "We exclude weekends and holidays from our data set."
- **Summary statistics (p. 13; Table 3, p. 32).** "The average highway is 3.2 lanes wide and
  carries approximately 4,400 vehicles per hour (in each direction). Average speed is 52.8 mph
  when the strike is not in effect and drops to 48.3 mph during the strike". "Peak vehicle
  flows are 1% lower during the strike, in part because increased congestion reduces roadway
  capacity." Table 3, VMT-weighted, delay relative to 60 mph 0.41 and 0.61 min/mile; share of
  time occupied 0.110 and 0.125; detectors in service 720 and 640.
- **Design (p. 14).** Local linear regression discontinuity on date, "a bandwidth of 28 days
  on each side of the threshold", day-of-week and detector fixed effects, VMT weights,
  standard errors clustered by day and detector.
- **Delay (pp. 15–16; Table 4, p. 33).** "The average delay increases by 0.19 minutes per mile
  (t = 4.7), or 47% of the pre-strike average delay." US 101, paralleling the Red Line subway:
  "Average delay increases by 0.33 minutes per mile (t = 4.4), or 90% of the pre-strike
  average." Freeways not paralleling a major line: "Average delay increases by 0.13 minutes
  per mile (29%)". Table 4 strike coefficients and pre-strike delays: all 0.194 and 0.409; US
  101 0.332 and 0.369; I-105 (Green Line) 0.218 and 0.264; I-110 and I-710 (Blue Line) 0.190
  and 0.357; I-10 (Rapid 720 bus) 0.357 and 0.600; other 0.125 and 0.434. "Average delay
  increases as the strike continues" (p. 15).
- **By period (p. 16).** Morning peak, all freeways: "Average delay increases by 0.31 minutes
  per mile (67%)"; "Morning delays increase 123% and 106% on freeways that parallel the Red
  Line and Green Line respectively." Evening: "0.16 minutes per mile (41%) across all major
  freeways". "The increase in average delay on freeways that do not parallel major transit
  lines, reported in Column (6), is statistically insignificant."
- **Occupancy (p. 16).** "The share of time occupied increases 1.3 percentage points (t =
  4.1), or 12% of the pre-strike level."
- **Flow (p. 17; Table 8, p. 37).** "Vehicle flows fall by 31 cars per hour (t = 3.2) during
  peak hours, or 2.2% of pre-strike levels." "It may seem counterintuitive that vehicle flows
  decrease when transit shuts down, but this occurs because traffic throughput decreases as
  congestion increases". Over all hours, the 95% interval for the flow change is "–1.3% to
  +1.0% of pre-strike levels". "we cannot rule out larger changes in VMT on arterial roads as
  freeways slow down." Table 8, pre-strike hourly flow per lane 1,399 (all) and 1,576 (US 101);
  strike coefficients −31.3 and −68.2.
- **Placebos (p. 18; Table 9, p. 38).** On freeways in Orange and Ventura counties, "Average
  delay increases by a statistically insignificant 0.02 minutes per mile (12% of the
  pre-strike level)." A placebo strike from October 12, 2004 gives "a statistically
  insignificant 0.06 minutes per mile (14% of "pre-strike" levels)". A plain before-and-after
  comparison on the control freeways would have found "peak-period delays increased 32.3% (t
  = 7.0)" (p. 12, note 13).
- **Long run (p. 22).** With a long-run elasticity of −0.67, "the long-run effect on delays is
  between 56% of the short-run effect (on heavily affected freeways) to 63% of the short-run
  effect (on lightly affected freeways)".
- **Generality (pp. 25–26).** "The exact magnitudes of the effects are thus unlikely to
  generalize to other U.S. urban areas." "The effects are less applicable to smaller urban
  areas (e.g., Buffalo, Fresno, Madison, or Omaha), where congestion levels are three to four
  times lower than in Los Angeles."

## Defects noticed

- **"between 53% and 81%".** For columns 3 to 5 the text gives that range (p. 15), but Table 4's
  I-105 coefficient over its pre-strike delay, 0.218 over 0.264, is about 83%, and I-10's
  0.357 over 0.600 is about 60%.
- **Freeways only.** No arterial or surface-street data; the paper's own congestion-cost
  scenario that includes arterials assumes the same delay increase there (p. 19).
- **Fewer detectors during the strike.** 720 against 640 in service (Table 3); detector fixed
  effects are used to handle this (p. 13), but which detectors dropped out is not reported.
- **Season near the end.** Delays rise toward Thanksgiving even without a strike (p. 18), and
  the strike began the day after a three-day weekend (p. 18). The placebo year is a check
  against this, not a proof.
- **The 4% traffic count increase** attributed to the city transportation department (p. 12,
  note 13) is cited from a newspaper and was not read here.
- **Working paper, not the journal version.** Numbers may have changed in the American
  Economic Review article, which was not read.
