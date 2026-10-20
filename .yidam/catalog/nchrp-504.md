---
name: NCHRP Report 504
description: "Fitzpatrick et al. 2003, Design Speed, Operating Speed, and Posted Speed Practices — free-flow speeds at 78 sites in six states against roadway variables; summary, field-study analysis, Table 13 and the regression Tables 14–18 read."
type: report
obtained: true
retrieved: 2026-10-20
location:
  - kind: url
    value: https://onlinepubs.trb.org/onlinepubs/nchrp/nchrp_rpt_504.pdf
    description: "report PDF from TRB, 50 pages (sha256 307b08f3…); summary, field study, Table 13 and Tables 14–18 read"
---

K. Fitzpatrick, P. Carlson, M. Brewer, M. Wooldridge and S.-P. Miaou, *Design Speed, Operating
Speed, and Posted Speed Practices*. NCHRP Report 504, Transportation Research Board, 2003.

**What was read:** the summary, the field-study analysis and Table 13, later its plot 13.10 and the conclusions on curb and gutter, and on 2026-10-20 the regression Tables 14–18 and the text around them.
- **Method.** Cross-section of free-flow spot speeds on tangent sections, away from signals and
  curves, with vehicles at headways under 5 s removed. The data came from 78 sites, which "were
  divided into four functional classes: suburban/urban (S/U) arterial, S/U collector, S/U local,
  and rural arterial". "The number of sites available in each of the four functional classes for
  analysis is 35, 21, 13, and 9, respectively." Lane width per lane was among the variables
  collected.
- **Table 13.15** (printed p.34) is a scatter of speed against lane width. Its caption says
  "This plot shows no relationship between lane width and speed." Read from the plot image,
  lane widths span roughly 9 to 24 ft and cluster at 10–13 ft. The widest points are local
  streets.
- **Graphical evaluation:** "Lane width: No relationship was apparent between lane width and
  speed."
- **Plot 13.10, shoulder width** (Table 13, printed p.33) puts roads with curb and gutter at
  −4 on the shoulder-width axis. Its comment: "Roadways with curb and gutter had speeds across
  the entire range seen on roadways with shoulders (25 to almost 60 mph). There is no evidence
  that the presence of curb and gutter results in lower speeds for a facility." The
  conclusions (printed p.87) repeat it. The same comment notes that roads with shoulders of
  6 ft or more had speeds above 50 mph "(with one exception)". The plot does not separate
  kerbed sites by lane width or class beyond the arterial "C&G" legend.
- **Regression:** posted speed limit was the explanatory variable. The only other variable
  with a t-statistic above 1 was access density (t ≈ ±1.31, "approximately a 20 percent alpha
  level").

No lane-width effect size or p-value is reported. The per-class samples are small, and the rural
arterial class has nine sites.

## The regression tables, read 2026-10-20

- **Site rules** (Table 11): grade within ±4%, level to rolling terrain, adequate sight
  distance, 0.1 mi from a horizontal curve and 0.2 mi from a signal or stop sign. Speeds were
  taken by lidar on weekdays in daylight on dry pavement, free-flowing vehicles only, at 5 s
  headway and 3 s tailway. Cities: Little Rock, St. Louis, Nashville, Portland, Boston,
  College Station and Houston.
- **Posted limit alone** (Table 14): across all 78 sites, the 85th percentile speed is
  7.675 + 0.980 × the posted limit (t = 7.18), adjusted R² 0.901. The 15th, 50th and 95th
  percentiles have slopes 0.952, 0.966 and 0.993.
- **The authors' caveat** (field-study text, beside Table 13): "The 85th percentile operating speed is a factor in
  selecting a posted speed, generally being used as a starting point from which the speed
  limit is selected". And: "posted speed limit can be a surrogate for several factors
  associated with the roadway."
- **Adding road variables** (Table 15): with access density (for limits of 45 mph or less),
  the limit's slope is 0.831 and access density's −0.054 mph per access point per mile
  (t = −1.31), R₀² 0.923. "Except for posted speed limit, no other roadway variables were
  statistically significant at a 5 percent alpha level." A stepwise selection found no other
  variable significant "even at a 20 percent alpha level".
- **By class** (Table 16): the limit's slope is 0.963 (t 4.50, R₀² 0.86, n 35) on suburban
  and urban arterials, 0.639 (t 1.14, 0.41, n 21) on collectors, 0.776 (t 0.41, 0.14, n 13)
  on local streets and 0.517 (t 3.02, 0.81, n 9) on rural arterials. The weak fit on
  collectors and locals is put down to "the narrow posted speed limit range within each
  functional class and smaller sample size".
- **Collectors with one more variable** (Table 17, n 22): access density −0.059 (t 1.05), or a
  two-way left-turn lane −7.860 (t −1.10) and no median −2.593 (t −0.56). The authors find the
  median coefficient "not as logical", with only two sites having a two-way left-turn lane.
- **30 mph sites** (Table 18, n 15): parking along the street −7.565 mph (t −0.99), intercept
  40.401, R₀² 0.50. "Because of the low t-value, this interpretation should be used with
  caution."
- **Local streets** (summary): even with "no pavement markings, on-street parking, two
  lanes, etc.", 85th percentile speeds "still ranged between 26 and 42 mph for the 13 sites."

## Defects noticed

- **The limit is not independent of the speed.** Limits are set from measured 85th
  percentiles, so a slope near 1 is partly the speed predicting itself. The cross-section
  cannot say what the sign does.
- **Few sites per class and wide intervals.** No road variable reaches the 5% level, but the
  point estimates for parking and a left-turn lane are 7–8 mph, so the data cannot rule out
  large effects either.
- **Tangents away from controls only.** Curves, signals and calming devices were excluded by
  design.

