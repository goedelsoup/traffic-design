---
name: "Leeds City Council — Leeds city centre footfall data (hourly camera counts), May 2022–April 2024, on rail strike days in runs and alone, winter and the rest of the year"
description: "Daily footfall at the 8 current Leeds city-centre counters on 37 national rail strike days of 2022–2024, each against the same weekday one and two weeks either side; whether strikes that came two or three in a week cut walking more than lone ones, and whether winter strikes cut more than strikes in March–October, set before running, with weekdays, the 2022–23 dispute and the day after as checks."
type: dataset
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: url
    value: https://datamillnorth.org/dataset/leeds-city-centre-footfall-data
    description: "Data Mill North, Leeds City Council, \"Leeds city centre footfall data\"; the same 579 CSV files as the clock-change reading (of the 579 CSVs concatenated in name order, sha256 8d08e23f…)"
  - kind: url
    value: "https://en.wikipedia.org/w/index.php?title=2022%E2%80%932024_United_Kingdom_railway_strikes&oldid=1377487652"
    description: "Wikipedia, \"2022–2024 United Kingdom railway strikes\", revision 1377487652, the wikitext of the first strike reading (sha256 f660335d…), here parsed by union column"
---

Leeds City Council, *Leeds city centre footfall data*, read an eighth time, against the same
Wikipedia revision as the
[first strike reading](leeds-city-centre-footfall-2022-2023-rail-strike-days.md). That
reading found that strikes in December and January cut walking more than strikes in June to
October, 0.861 against 0.942. It could not tell whether that was because the winter strikes
came in runs or because of the season. This reading takes the strikes to October 2023 and
sorts them both ways. The dates and classes were fixed before any count was read.

## What was read

- **Counts.** Daily totals at the 8 current counters, May 2022 to April 2024, complete with
  all 24 hours and a total above zero, as in the first strike reading.
- **Strike dates.** The article's two tables of action, read by their ASLEF, RMT and TSSA
  columns. A date counts if the ASLEF or RMT cell says Strike and is not struck through, not
  limited by a footnote to South London trams, Rail Gourmet caterers or London Underground,
  and not one of the rolling regional strikes whose operator varied by day (December 2023,
  January–February 2024, April and May 2024). RMT struck on 20 and 22 July 2023 only, by the
  table's footnote. 24–27 December 2022 were left out. Two ASLEF dates come from the article's
  text, as in the first reading: 30 July and 26 November 2022. That gives 37 dates.
- **Action days.** Every date in any row of the tables, including overtime bans and
  TSSA-only days, as well as the strike dates. No action day serves as a control.

## Set before running

- **Classes.** A strike date is in a **run** if another strike date falls within three days
  of it either side, and **single** otherwise. **Winter** is November–February.
  - Mar–Oct runs, 18 dates: 21, 23 and 25 June, 27 and 30 July, 18 and 20 August, 5 and 8
    October 2022; 12, 13 and 31 May, 2 and 3 June, 20 and 22 July, 1 and 2 September 2023.
  - Mar–Oct singles, 7 dates: 13 August and 1 October 2022; 29 July, 26 August, 30 September
    and 4 October 2023; 1 March 2024.
  - Winter runs, 11 dates: 13, 14, 16 and 17 December 2022; 3–7 January and 1 and 3 February
    2023.
  - Winter single, 1 date: 26 November 2022. Too few to test, and reported only.
- **Estimator.** As in the first strike reading: for each counter and strike date, the
  counts against the same weekday 7 and 14 days before and after. A control may not be an
  action day, the day after one, a bank holiday, or in 22 December–6 January. A
  Mantel–Haenszel ratio over counter × date, with a bootstrap over dates within each class.
- **Primary contrasts**, ratios of class ratios with independent bootstraps, 1,000 draws:
  - **A.** Mar–Oct runs ÷ Mar–Oct singles: the effect of a run, with the season held.
  - **B.** Winter runs ÷ Mar–Oct runs: the effect of the season, with runs held.
- **Checks**, 400 draws: 1. weekdays only, for A and B; 2. for B, Mar–Oct runs of the
  2022–23 dispute only, to February 2023; 3. each class alone; 4. the day after a run's last
  date, and after a single.
- **Reading rule.** An interval of A below 1 means runs cut more. An interval of B below 1
  means winter strikes cut more.
- **Expectation.** A 0.97–1.02, B 0.90–0.96: the season, not runs.

## Primary result

| Contrast | Ratio | 95% interval | Dates |
|---|---:|---:|---:|
| **A. Runs ÷ singles, Mar–Oct** | **1.029** | **0.960–1.095** | 18 / 7 |
| **B. Winter runs ÷ Mar–Oct runs** | **0.918** | **0.873–0.965** | 11 / 18 |

By the rule set before running, strikes in runs did not cut walking more than lone strikes.
Strikes in winter cut it more, by about 8% beyond the March–October cut. Both lie within the
expected ranges. Each counter had data on every strike date, 8 counter-days a date.

| Check | Result | 95% interval | Dates |
|---|---:|---:|---:|
| 1A. Weekdays, runs ÷ singles | 1.033 | 0.922–1.162 | 10 / 2 |
| 1B. Weekdays, winter ÷ Mar–Oct runs | 0.929 | 0.869–0.994 | 9 / 10 |
| 2B. Winter ÷ Mar–Oct runs to February 2023 | 0.918 | 0.866–0.979 | 11 / 9 |
| 3. Mar–Oct runs | 0.922 | 0.893–0.947 | 18 |
| 3. Mar–Oct singles | 0.896 | 0.845–0.946 | 7 |
| 3. Winter runs | 0.846 | 0.815–0.883 | 11 |
| 3. Winter single, 26 November 2022 | 0.980 | | 1 |
| 4a. Day after a run's last date | 0.930 | 0.868–0.997 | 11 |
| 4b. Day after a single | 0.991 | 0.897–1.085 | 7 |

Lone strikes in March–October cut walking by about a tenth, as much as runs did. The day
after a run's last strike was still about 7% down. The day after a lone strike was not.

## Checks after the primary result

Added after the primary result, because the December strikes' controls fall in the weeks
before Christmas. Those weeks carry more walkers in Leeds than the autumn, by about a tenth
on weekdays in 2022 in the
[pre-Christmas reading](leeds-city-centre-footfall-2008-2025-pre-christmas.md). They were not
set before running.

| Check | Result | 95% interval | Dates |
|---|---:|---:|---:|
| Winter runs, no December control | 0.892 | 0.862–0.930 | 8 |
| B without December controls | 0.968 | 0.927–1.028 | 8 / 18 |
| Winter runs in December | 0.864 | 0.818–0.930 | 4 |
| Winter runs in January | 0.808 | 0.775–0.846 | 5 |
| Winter runs in February | 0.883 | 0.869–0.897 | 2 |
| January–February runs ÷ Mar–Oct runs | 0.904 | 0.853–0.952 | 7 / 18 |

With no December day as a control, the December strikes have no controls left, and the
winter runs' ratio rose to 0.892. The contrast with March–October shrank to about 3%, and its
interval spans 1. The early-January strikes, the deepest, still had controls in 20–24
December among their four.

## Defects noticed

- **Season and Christmas are tangled.** Winter strikes fell either side of Christmas. Their
  controls include the pre-Christmas weeks, when more people shop, and the weeks after it,
  when fewer do. The pre-set contrast does not hold that apart.
- **Few lone strikes.** Seven in March–October, of which two were weekdays. Contrast A has a
  wide interval, and a run effect of a few per cent either way is not ruled out.
- **The strikes differ.** RMT strikes stopped most services; ASLEF strikes stopped the
  drivers at some operators only. The classes mix the two, and the lone strikes are mostly
  ASLEF ones in 2023.
- **Overtime bans** ran beside many 2023 strikes and thinned services on days around them.
  They are excluded as controls but may still reach the controls' neighbours.
- **One city**, and the walkers on its central shopping streets.
