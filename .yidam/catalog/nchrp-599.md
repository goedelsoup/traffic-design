---
name: NCHRP Report 599 — Default Values for Highway Capacity and Level of Service Analyses
description: "Zegeer et al. 2008, NCHRP Project 3-82; default HCM inputs checked against US field data; the summary of findings, the K-factor table, the peak hour factor sections for intersections (Table 19) and for freeways and highways (Table 17), the freeway heavy-vehicle table, the driver-population text and the pedestrian walking-speed section read."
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

**What was read:** the summary of recommended defaults (pp. 4–5, 7), the K-factor discussion
(pp. 16, 22), the section "PHFs for Interrupted Flow Facilities" (pp. 47–51), the section
"PHFs for Uninterrupted Flow Facilities" (pp. 37–43), Table 16 on freeway heavy vehicles
(pp. 39–40), and the driver-population paragraph on basic freeway segments (p. 26).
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

- **Freeway PHF data** (p. 40). Counts "collected in 15-min intervals—primarily in 2006",
  mostly Tuesday to Thursday, from Caltrans, Florida, Idaho, Ohio and Wisconsin DOTs. Peak
  hours were "the highest hourly volumes that occur within 2-hr periods including 7 to 9 a.m.,
  11 a.m. to 1 p.m. (midday), and 4 to 6 p.m.", and PHFs were computed "for each direction".
  There is no northeast-region data (Table 17).
- **Freeway PHF distribution** (p. 41). "A total of 250 observations are included. The mean,
  median, and mode of the data are 0.94, 0.95, and 0.96, respectively." Multilane highways:
  24 observations, mean 0.87; two-lane highways: 93 observations, mean 0.82.
- **Table 17** (p. 42), freeway observations and mean PHF.
  - Time period: AM 91, 0.92; midday 70, 0.94; PM 88, 0.95.
  - Hourly volume per lane: < 500, 19, 0.89; 501–1,000, 55, 0.93; 1,001–1,500, 109, 0.94;
    1,501–2,000, 50, 0.95; 2,001+, 16, 0.95.
  - Region: southwest 0.93, southeast 0.94, northwest 0.93, midwest 0.94.
- **Freeway trends and recommendation** (pp. 42–43). "There is a consistent trend in the data by
  time of day, with lower PHFs observed in the a.m. and higher PHFs observed in the p.m. There
  is also a consistent increase in the mean freeway PHF as the volume per hour per lane
  increases." "The recommended freeway PHF is 0.94". The multilane and two-lane means are not
  adopted: "no change from the current default value of 0.92 is recommended".
- **Summary disagrees with the chapter** (p. 4). The summary of findings for uninterrupted
  flow says "PHF did not vary by geographic region, time of day, or metro area size" and that
  the data "generally support the continued use of the existing HCM Default Values", which are
  "0.88 (rural) and 0.92 (urban)". This contradicts the chapter's time-of-day trend and its
  0.94 freeway recommendation.
- **Freeway heavy vehicles** (Table 16, pp. 39–40). Default peak-period %HV by state and
  population size, from HPMS. For areas over 250,000, state means run from 3% (Alaska, Hawaii)
  to 14% (Arkansas, Indiana); for areas under 5,000 they run up to 36% (Nebraska). The HCM
  defaults were 10% rural and 5% urban (p. 4). Heavy vehicles are those with "more than four
  tires touching the pavement", which takes in trucks, buses and recreational vehicles (p. 35).
- **Driver population** (pp. 7, 26). "In general, HCM analyses should assume a driver population
  factor of 1.00", lower only for "sporting events or tourist routes". A 1997 Florida study put
  the factor at 0.85 to 1.0, and the HCM 2000 uses 0.85 where "a significant portion of the
  driver population consists of recreational drivers".
- **Driver population, the chapter** (pp. 62–65, PDF 68–71), read in a later pass. The HCM
  quoted on p. 62: "whereas data are sparse and reported results vary substantially,
  significantly lower capacities have been reported on weekends, particularly in recreational
  areas". Footnote 1 (p. 62), repeated as default guidance (p. 65): "Tourist routes refer to
  roads used primarily by infrequent visitors, such as freeways leading to some of the western
  National Parks. The term does not include freeways to or in resort areas where most drivers
  are regular users of the road." Al-Kaisy and Hall (2001), at a construction zone: "the a.m.
  peak period has 7% more capacity than the p.m. peak period and 15% more capacity than the
  weekend peak period" (p. 63). Table 31 (p. 63), mean capacity AM / PM pcphpl over 11 days:
  1982/1829, 2064/1952, 2057/1937, 1866/1775, 2066/1856, 1723/1634, 1961/1773, 1926/1824,
  2001/1809, 2022/1811, 1970/1906; mean 1967/1828, ratio 0.929, daily ratios 0.895 to 0.967.
  The reader's t interval on the 11 daily ratios is 0.912–0.946. Lu et al. (1997, Orlando)
  is set aside because it "does not address capacity" (p. 63). The local method (pp. 63–65):
  measure queue discharge at a bottleneck with a queue upstream and free flow downstream, in
  the weekday a.m. peak ("from 5 a.m. to 8 a.m. consists of almost entirely commuters", p.
  64) and at the time of interest, and take the ratio; "one can also use different times of
  year (as Lu et al. did)" (p. 65).
- **Driver-population discrepancies.** Table 31's printed ratios differ from the ratios of its
  printed capacities by up to 0.001 (e.g. day 11, 1906/1970 = 0.968 against 0.967), probably
  from unrounded capacities. The weekend 15% is stated in the text but no weekend rows are
  printed. Pp. 7 and 26 attribute the 0.85–1.0 range to the Florida study, while p. 63 says
  that study does not address capacity.

- **Base saturation flow** (pp. 24, 51–53; summary pp. 7–8), read in a later pass. Sources:
  "NCHRP Project 3-72 research; FDOT research; field measurements in Tucson, Arizona; five
  communities in Oregon (Woodburn, Salem, Milwaukee, Tigard, and Albany); and published papers
  reporting findings in Maryland, Indiana, Texas, and Nevada" (p. 51): 15 intersections, 33
  Florida approaches, eight in Tucson, seven in Oregon. "No data were available from the
  Northeast region." (p. 51). "A total of 124 observations are included. (The data
  represented base saturation flow rates without adjustments for lane width or other input
  parameters.) The mean, median and mode of the data are 1,850, 1,860 and 1,875 vehicles per
  hour of green (vphg) (pc/hr/ln). [...] When the observed base saturation flow rate is
  weighted by the number of headway observations that make up the mean at each site, the
  resulting mean is 1,894 pc/hr/ln." (p. 52). "Consolidating the data into two groups yields a
  mean of 1,900 pc/hr/ln for city sizes greater than 250,000 and a mean of 1,750 pc/hr/ln for
  city sizes less than 250,000." (p. 52). Table 21 (p. 53), number / weighted mean / median /
  ±95% limit: Southwest 22 / 1923 / 1904 / 29; Southeast 38 / 1825 / 1817 / 36; Northwest 25 /
  1822 / 1804 / 56; Midwest 39 / 1917 / 1971 / 40; Northeast 0; >1.5M 55 / 1883 / 1865 / 27;
  250K to 1.5M 23 / 1913 / 1899 / 37; 50K to 250K 25 / 1747 / 1688 / 40; <50K 21 / 1740 /
  1738 / 40. Table 22 recommends 1900 for >250K and 1750 for <250K. History (p. 24): "In the
  1985 HCM, the base saturation flow rate was 1,800 pc/hr/ln. [...] the default value in the
  1994 HCM was changed to 1,900 pc/hr/ln." The years of the field data are not given.
- **Saturation-flow discrepancies.** Table 20 (p. 52) sums to 134 by region and 134 by
  population, against 124 in the text and in Table 21. The summary (p. 7) calls 1,894 the mean
  "(for larger cities)", while p. 52 gives it as the weighted mean of all 124. Table 22 heads
  its column "Median BSF" for values the text calls consolidated means. The Table 21 footnote
  reads "The CL = 1.94*STDEV/ N", probably 1.96 and √N.
- **Pedestrian walking speeds and start-up times** (pp. 6, 55–58, PDF 14 and 61–64), read in
  a later pass. The front-matter pages run at a different offset from the chapters. Table 24
  (p. 56) lists HCM 2000's defaults: 4 ft/s at signals and on streets, "4 ft/s for a ped mix
  with up to 20% elderly (65 years+)" and "3.3 ft/s for a ped mix with an excess of 20%
  elderly" on exclusive pedestrian facilities, 5 ft/s on shared paths. The 4.0 ft/s
  "represents the 15th percentile pedestrian population" (p. 55). "Elderly walking speed
  observations range from 2.8 to 3.5 ft/s. Although there is no universal value for
  pedestrian walking speeds, it is clear that the current HCM default value of 4.0 ft/s does
  not sufficiently accommodate elderly pedestrians" (p. 56). Table 27 (p. 58), "Summary of
  pedestrian speed studies": Fitzpatrick et al., 42 sites in seven states, 2005, "3.8 ft/s
  15th percentile walking speeds <60 years of age" and "3.5 ft/s 15th percentile walking
  speeds > 60 years of age or less able"; Gates et al., 11 sites, 2005, "2.9 ft/s for
  locations with 100% peds > 65 years of age" and "3.6, 3.5, 3.4, 3.3 ft/s for 20, 30, 40,
  and 50% mix of peds > 65 years of age"; Knoblauch et al., 4.0 and 3.1 ft/s 15th
  percentiles under and over 65; Staplin et al., 2.8 ft/s, "Older pedestrians". "Given the
  range of speeds collected for elderly pedestrians (between 2.8 and 3.5 ft/s), the use of
  3.3 ft/s is a reasonable value where there is limited data regarding the proportion of
  elderly pedestrians" (p. 58). Start-up times: the HCM default is 3.2 s (p. 55); Knoblauch
  et al. gave "3.06 and 3.75 s start-up times" for under and over 65 (p. 6). The report
  collected no pedestrian field data of its own; these are cited values.
- **Pedestrian-speed discrepancies.** Table 25 (p. 57) prints the draft MUTCD row as "3.0 ft/s
  for a minimum FDW from curb to far side" and "3.5 ft/s for a minimum Walk + FDW from 6'
  (ramp length) behind the curb", the reverse of the text on pp. 56–57 and of Table 26's
  footnotes, which give 3.5 ft/s for the Flashing Don't Walk and 3.0 ft/s for Walk plus
  Flashing Don't Walk. The summary (p. 6) gives Fitzpatrick et al.'s older walkers 3.03 ft/s
  and a recommendation of 3.0 ft/s for them, while Table 27 gives their over-60 15th
  percentile as 3.5 ft/s. Table 27 does not say whether the Gates values are percentiles.

Not read: heavy-vehicle sections other than Table 16, and the
appendixes. The table does not state whether "total intersection volume" is
the peak-hour count; the volume bins sum to 2,507 observations while the time-period rows sum
to 2,320.
