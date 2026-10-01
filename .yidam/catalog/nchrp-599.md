---
name: NCHRP Report 599 — Default Values for Highway Capacity and Level of Service Analyses
description: "Zegeer et al. 2008, NCHRP Project 3-82; default HCM inputs checked against US field data; the summary of findings, the K-factor table and the section on peak hour factors at intersections (Table 19) read."
type: report
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://doi.org/10.17226/22061
    description: DOI, from Crossref
  - kind: url
    value: https://web.archive.org/web/2015id_/http://onlinepubs.trb.org/onlinepubs/nchrp/nchrp_rpt_599.pdf
    description: Wayback copy of the TRB PDF (read)
---

J. D. Zegeer, M. Vandehey, M. Blogg, K. Nguyen and M. Ereti, *Default Values for Highway
Capacity and Level of Service Analyses*. NCHRP Report 599, Transportation Research Board,
Washington, DC, 2008. NCHRP Project 3-82, ISBN 978-0-309-09931-8. Authors, title, year,
project number and ISBN are from the title page and imprint page (pp. 3–4 of the PDF). The
DOI is from Crossref. Pages below are printed page numbers.

**What was read:** the summary of recommended defaults (pp. 4–5), the K-factor discussion
(pp. 16, 22), and the section "PHFs for Interrupted Flow Facilities" (pp. 47–51).
- **Definition** (p. 47). "The HCM defines PHF as 'a measure of traffic demand fluctuation
  within the peak hour.' This can be computed by dividing the peak hourly volume by the peak
  15-min flow rate within that peak hour." Approach or movement PHFs are "fundamentally
  flawed" because they assume each approach or movement peaks in the same 15 minutes, "which
  rarely occurs. The result is a high likelihood of overestimating the total volume during the
  peak 15-min time period." "The total intersection volume method … is the only method that
  yields the correct total intersection flow rate."
- **Data** (p. 48). Seven sources; "All data for PHF estimation were based on actual traffic
  counts collected in 15-min intervals—mostly in 2005 and 2006. Further, most data are typical
  weekday counts (i.e., Tuesday, Wednesday, or Thursday)". The largest source "comprised over
  2,000 intersection counts at signalized and unsignalized intersections in Arizona, Idaho,
  California, Florida, Maryland, Oregon, Utah, and Washington."
- **Distribution** (p. 48). "The PHF mean, median, and mode of the data were found to be 0.89,
  0.93, and 0.93 to 0.94, respectively. Removing the few outliers with PHF values of less than
  0.70 resulted in a mean PHF of 0.90."
- **Table 19** (p. 50), observations, mean and median PHF.
  - Time period: AM 726, 0.85, 0.87; midday 232, 0.92, 0.94; PM 1,362, 0.90, 0.92.
  - Total intersection volume: 0–500, 401, 0.79, 0.82; 501–1,000, 498, 0.87, 0.89;
    1,001–1,500, 452, 0.90, 0.91; 1,501–2,000, 338, 0.91, 0.92; 2,001–2,500, 259, 0.92,
    0.93; > 2,500, 559, 0.93, 0.94.
  - Control: signalized 1,794, 0.89, 0.91; two-way stop 618, 0.87, 0.89; all-way stop 89,
    0.88, 0.90.
  - "78% of the data is represented in the northwest region." (p. 49)
- **Trends** (p. 49). "with the exception of the total intersection volume and time of day,
  most of the variables do not indicate any trend in the mean or median." "At lower total
  volumes, there is more variation in the PHF." "The a.m. peak period has a greater spread and
  a lower peak PHF than the p.m. peak period … The a.m. peak period primarily consists of
  commuter trips, while the p.m. peak period contains different types of trips including
  tourist, shopping, and school trips. Hence, the p.m. peak period traffic is more evenly
  spread over the hour, resulting in higher PHF."
- **Recommendation** (pp. 5, 49–50). "The current default value of 0.92 should be used when the
  total entering volume is greater than 1,000 vehicles. Consider using a PHF of 0.90 or less
  when the total entering volume is less than 1,000 vehicles." "the a.m. peak period PHF is
  likely to be lower than the p.m. peak period PHF." The intersection PHF regresses on the
  major-street PHF as y = 0.9301x + 0.0549, R² = 0.836 (Figure 13, p. 49).
- **K-factors** (p. 22, Table 4, from HCM 2000 Exhibit 8-9). K100 is 0.091 (urbanized), 0.093
  (urban and transitioning), 0.095 (rural developed) and 0.100 (rural undeveloped). "the K100
  factors reflect the 100th highest hour" (p. 16); "where K30 factors are used, the resulting
  adjustment to a peak hour volume for analysis purposes will be higher."

Not read: the uninterrupted-flow PHF section, heavy-vehicle, saturation-flow and pedestrian
sections, and the appendixes. The table does not state whether "total intersection volume" is
the peak-hour count; the volume bins sum to 2,507 observations while the time-period rows sum
to 2,320.
