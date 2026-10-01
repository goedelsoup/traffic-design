---
name: "Beacher, Fontaine & Garber 2004 — Evaluation of the late merge work zone traffic control strategy (VTRC 05-R6)"
description: "Virginia Transportation Research Council final report comparing the static late merge (use both lanes to the merge point, then take turns) with conventional MUTCD lane-closure signing, by VISSIM simulation of 2-to-1, 3-to-1 and 3-to-2 closures and by a before-and-after field test at one arterial 2-to-1 closure in 2003; read in full."
type: report
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.vdot.virginia.gov/vtrc/main/online_reports/pdf/05-r6.pdf
    description: VTRC PDF, 68 pages, as read
---

A. G. Beacher, M. D. Fontaine and N. J. Garber, *Evaluation of the Late Merge Work Zone
Traffic Control Strategy*. Final Report VTRC 05-R6, Virginia Transportation Research Council,
Charlottesville, August 2004. Details from the title page; the report has no DOI. Two papers
from the same work appeared in *Transportation Research Record* in 2005 (DOIs
10.1177/0361198105191100104 and 10.1177/0361198105191100105, per Crossref); they were not
read.

## What was read

The whole report through the Recommendation (pp. iii–55); the appendices were skimmed.

- **The idea.** "With the late merge, drivers are instructed to use all lanes to the merge
  point and then take turns proceeding through the work zone." (Abstract.)
- **Why it is proposed.** The very nature of lane closures "tends to separate drivers into two camps: those that
  vacate the closed lane as soon as possible and those that stay in the closed lane as long as
  possible to avoid waiting in the queue, a movement called “queue jumping.”" One response is
  "lane straddling," where a truck straddles both lanes, which "may actually reduce the
  throughput at the merge point because of the large gaps between vehicles that often form."
  (Literature review, p. 12.)
- **Earlier studies, as reported.** A Nebraska study of a 2-to-1 closure found the late merge
  "resulted in 75 percent fewer forced merges and an increased capacity (throughput) of 1,730
  pcph versus 1,460 pcph for the standard MUTCD lane merge." A Texas study of a 3-to-2 closure,
  1 day under each treatment, found queue length "reduced (7,800 to 6,000 feet), but this may
  have been due to early removal of the lane closure." (p. 16.) Of truck drivers surveyed in
  Pennsylvania, "73 percent of truck drivers did not believe the signs actually worked whereas
  60 percent of car drivers believed they did." (p. 17.) "A superior method is not readily
  apparent". (p. 17.)
- **Simulation design (pp. 3–5).** VISSIM; approach volumes 500, 1,000, 1,500 and 2,000 vphpl;
  0, 10, 20 and 30% trucks; 2-to-1, 3-to-1 and 3-to-2 closures; free-flow 60 and 70 mph; "Each
  discrete combination of variables was simulated 30 times". Turn-taking was set by priority
  rules, so "compliance with the late merge traffic control was close to 100 percent under
  congested conditions, which may or may not replicate what could be realistically seen in the
  field."
- **Simulation results.** 2-to-1: mean throughput 1,269.22 vph (MUTCD) against 1,274.47 (late
  merge), N = 960 each, F = 0.50, Sig. 0.48 (Tables 28–29). 3-to-1: 1,153.76 against 1,285.05,
  F = 331.31 (Tables 30–31). In the 2-to-1 case "throughput was lower with the late merge when
  the percentage of heavy vehicles was small" and rose above MUTCD as trucks increased (p. 32).
- **Field site.** Tappahannock, Route 17/360, "a four-lane divided arterial with an annual
  average daily traffic (AADT) of 21,863 in 2003. The percentage of heavy vehicles was about
  6.4." "Under congested conditions, 15-minute volume counts varied between 250 and 275
  vehicles through the work zone." The study area "included three traffic lights and additional
  access points and crossovers". (p. 41.) MUTCD data 9 July–12 August 2003, late merge 13
  August–26 September (p. 45). A second site, Eltham, had too little congestion: "it was
  impossible to generate any statistically meaningful conclusions" (p. 44).
- **Field results (pp. 45–52).** "turn-taking behavior was not adopted as readily by motorists
  as had been hoped. Further, lane straddling was still prevalent, especially by trucks."
  Share of vehicles in the closed lane: 33.66% (MUTCD, N 34) against 38.81% (late merge, N
  100), F = 9.04 (Tables 36–37). Throughput 255.74 against 258, Sig. 0.54 (Tables 38–39).
  Time in queue: "there is not a statistically significant difference between the two
  models"; the late merge began to save time "When queue lengths exceeded approximately 1,800
  feet", with savings "on the order of an improvement of 3 percent, when queue lengths exceed
  3,000 feet". Crashes in the advance warning area: two in 35 days under MUTCD and two in 51
  days under the late merge, each one rear-end and one angle.
- **Guidelines (p. 54).** The late merge "should be considered for 2-to-1 lane closure
  configurations to improve throughput when large numbers of heavy vehicles are present (>20
  percent) for the majority of the time and congestion and queuing are often present." For
  3-to-1 closures "there are no documented evaluations of the deployment of the late merge in
  this configuration."

## Defects noticed

- **One usable site, on an arterial.** The only field result comes from a signalised arterial
  with access points; the simulations model freeways. The authors say so (pp. 40, 53).
- **Throughput units.** The site description gives 250–275 vehicles per 15-minute count, and
  Table 38's throughputs of about 256 fall in that range, but the table labels them vph. They
  are probably vehicles per 15 minutes.
- **The truck threshold differs.** The field results (p. 48), abstract and guidelines say the
  late merge raised 2-to-1 throughput only from 20% heavy vehicles; the Conclusions (p. 54)
  say "at least 10 percent".
- **The sign of the time saving.** The text (pp. 50–51) says the savings were computed by
  subtracting the predicted MUTCD time from the predicted late merge time; the Figure 26
  caption reads "MUTCD – Late merge". Only the caption's order gives a positive saving.
- **Validation figure.** Table 7 checks the simulated late merge against an observed 2-to-1
  capacity of 1,450 vph from the Nebraska study, but the text gives Nebraska's late-merge
  throughput as 1,730 pcph and its MUTCD figure as 1,460.
- **"5.1 percent".** The closed-lane share rose from 33.7 to 38.8%, which the Conclusions call
  an increase "by 5.1 percent"; it is 5.1 percentage points.
- **Static signing left up all day.** At VDOT's request the late merge signs stayed up at all
  times, including uncongested periods (p. 45).
- **Probe runs in the open lane only.** Time in queue is the "worst case" for a driver who
  never used the closed lane (p. 8).
- **Before-and-after at one site, with seasonal traffic.** Congestion was "due to seasonal
  traffic to access the Rappahannock River" (p. 41), and the two treatments ran in different
  weeks of summer.
