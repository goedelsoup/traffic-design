---
name: "Shin et al. 2026 — Routing engines against children's GPS-tracked walks to school"
description: "GPS tracks of 233 Scottish children aged 10–11 walking to school (SPACES, 2015–2016), compared with 2024 walking routes from Google, Mapbox and OSRM and with a road-network shortest path: about two-thirds of each walked route fell within 20 m of an engine's route, and under half within 20 m of the road-only shortest path."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC13397760
    description: Europe PMC full text (PMC13397760), read in full via the fullTextXML endpoint
  - kind: url
    value: https://doi.org/10.1186/s12942-026-00473-7
    description: publisher DOI
---

H. Shin, J. R. Olsen, P. Mccrorie, F. Caryl, M. Smith and R. Mitchell, "Assessing the accuracy
of routing engines in replicating children's walking routes to school: a comparative study of
google, mapbox, and OSRM." *International Journal of Health Geographics* 25(1) (2026) 38, May
2026. Authors, title, journal, volume, issue, article number and date are from Crossref. The
licence is CC BY 4.0, per the full text.

## What was read

The whole article: Introduction, Data and methods, Results, Discussion, Conclusion, Tables 1–3
and the footnote on the engines. Figures 1–3 were seen only as captions; the supplement was not
read.

- **Sample, Data and methods.** From the SPACES study (Growing Up in Scotland), children aged
  10–11 wore GPS units logging every 10 seconds for eight days, May 2015 to May 2016. Of 774 who
  completed the protocol, 695 had valid data, and 233 were identified as having walked to
  school, by 07:00–09:00 tracks with speed never above 9 km/h and not sedentary on the
  accelerometer. The study "did not directly ask about travel mode to school".
- **Trimming.** GPS points within 20 m of home were dropped, and points after "the first GPS
  point within the school boundary" were excluded.
- **Measure.** Engine routes were buffered by 20 m, and overlap accuracy (OA) is the percentage
  of GPS points inside the buffer. Engine routes were queried in 2024, in walking mode.
- **Baseline.** Shortest-distance paths by Dijkstra on the Ordnance Survey MasterMap Integrated
  Transport Network, a road network: "the road-only network lacks pedestrian infrastructure".
  Three children could not be routed, so n = 230.
- **Overlap, Results.** Mean OA "was 67.6% (SD: 30%) for OSRM, 66.8% (SD: 31%) for Mapbox, and
  62.6% (SD: 31%) for Google". "The mean OA for the shortest-distance paths using ITS road
  networks was 47.3% (SD: 32.4%, n = 230)". No significant difference by sex, deprivation, or
  urban or rural setting (Table 1).
- **Distance, Table 2.** Mean distance: GPS 0.76 km; Google 0.83, Mapbox 0.82, OSRM 0.82; ITN
  road network 0.95 km, a mean difference of 207 m against GPS.
- **Distance and OA.** OA fell weakly with walked distance: r = −0.222 (OSRM), −0.202 (Mapbox),
  −0.134 (Google); r = −0.078 for the ITN baseline (p = 0.238).
- **Engines disagreed, Table 3.** All three engines within 5% for 78 children (33.4%); one
  discordant for 115 (49.4%); all different for 40 (17.2%).
- **Example, Fig. 2.** "All three routing engines pointed towards a main gate of the school, yet
  the child opted for the pedestrian gate."
- **Limitations.** Under-represents more deprived areas (quintiles 1–3 are 60% of Scotland but
  30% of the sample); GPS 2015–2016 against engine queries in 2024; a 20 m buffer "could
  encompass parallel streets or paths, potentially inflating OA"; no data on whether children
  walked alone, with peers or with an adult; only the journey to school.

## Defects noticed

- **The baseline figure differs within the paper.** The abstract gives 45.0% for the road
  shortest path; Results give 47.3% (n = 230); the Discussion says 47%.
- **The distance figures differ within the paper.** The text gives a GPS mean of "around 0.79
  km" and engine overestimates of 42 m (Google), 30 m (Mapbox) and 33 m (OSRM); Table 2 gives
  0.76 km and 75, 66 and 69 m.
- **The correlations differ within the paper.** The abstract and Discussion give r = −0.16 to
  −0.23; Results give −0.134 to −0.222.
- **The deprivation split differs.** Methods say 30% more deprived; Results say 37%; Table 1's
  n = 86 of 233 is 37%.
- **Wrong test named.** The Wilcoxon signed-rank test is for paired data; sex, deprivation and
  setting split children into independent groups, which needs a rank-sum test. The reported
  W values may be rank-sum statistics under the wrong name. This is the reader's reading.
- **The GPS distance is trimmed.** Dropping points within 20 m of home and after the school
  boundary, and summing straight lines between 10-second fixes, both shorten the GPS track, so
  the engines' apparent overestimate of distance may partly be an artefact. This is the reader's
  reading; the authors read it instead as children "not always following the shortest
  available path".
- **The baseline is not a route-choice test.** A road-only network cannot use footpaths, so its
  lower OA mixes route preference with missing paths.
- **Walkers inferred, not reported.** Travel mode was inferred from speed and accelerometer
  filters; children driven slowly, or walking with stops, could be misclassed.
- SPACES data are confidential and not public.
