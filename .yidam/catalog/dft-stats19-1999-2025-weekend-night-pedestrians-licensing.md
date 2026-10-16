---
name: "Department for Transport STATS19 — pedestrian casualties by hour of weekend and weekday nights, England and Wales against Scotland, three years either side of the Licensing Act 2003 second appointed day, and 2015–2025"
description: "Pedestrian casualties in Great Britain on Friday and Saturday nights (20:00–05:59) by hour, 1998–2011 and 2015–2025; the change in the 23:00-hour share across 24 November 2005 in England and Wales set against Scotland, whose own reform began in September 2009, with the primary test set before running."
type: dataset
obtained: true
retrieved: 2026-10-16
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-1979-latest-published-year.csv
    description: STATS19 collision file, read for date, day of week, time and police force
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-1979-latest-published-year.csv
    description: STATS19 casualty file, read for casualty class and age
  - kind: url
    value: https://www.legislation.gov.uk/uksi/2005/2091/made
    description: "The Licensing Act 2003 (Second appointed day) Order 2005, SI 2005/2091, article 2"
  - kind: url
    value: https://www.legislation.gov.uk/ssi/2007/472/made
    description: "The Licensing (Scotland) Act 2005 (Commencement No. 4) Order 2007, SSI 2007/472, article 3"
---

Department for Transport, *Road safety open data*; legislation.gov.uk.

## The reform dates

- England and Wales: the "second appointed day" for premises licences and club premises
  certificates under Schedule 8 of the Licensing Act 2003 "shall be 24th November 2005"
  (SI 2005/2091, art. 2). From that day licences converted under the Act, with any varied
  hours, took effect.
- Scotland: "So far as not already in force, the Licensing (Scotland) Act 2005 comes into force
  at 5.00 a.m on 1st September 2009" (SSI 2007/472, art. 3). So Scotland's licensing was
  unchanged through the after window used here, which ends in November 2008.

## What was read

- Every pedestrian casualty (`casualty_class` 3) with a recorded time, 1998–2011 and 2015–2025.
- **Weekend night** is Friday or Saturday 20:00–23:59 and the following Saturday or Sunday
  00:00–05:59. **Weekday night** is the same hours from Monday to Thursday nights.
- **England and Wales** are police forces 1–63, **Scotland** forces 91–98.
- **Before** is 24 November 2002 to 23 November 2005; **after** is 24 November 2005 to
  23 November 2008.
- Counts are this catalog's own tally.

**Set before running:** the share of weekend-night pedestrian casualties in the 23:00 hour,
the last hour before the old 23:00 closing, after against before, as an odds ratio. Primary:
England and Wales over Scotland, as a ratio of odds ratios with Woolf CI. Secondary: England
and Wales weekend over its own weekday nights; the share in 00:00–05:59; the share in
20:00–22:59; and the hour profile.

## Shares of night pedestrian casualties

| Share | England and Wales weekend, before → after | Scotland weekend | England and Wales weekday | E&W over Scotland | E&W weekend over weekday |
|---|---|---|---|---|---|
| **23:00 hour (primary)** | 16.4% of 9,224 → 14.9% of 7,978 | 11.4% of 1,009 → 15.1% of 1,000 | 14.2% of 7,005 → 12.3% of 5,638 | **0.64 (0.49–0.84)** | 1.04 (0.91–1.19) |
| 00:00–05:59 | 41.9% → 44.0% | 47.9% → 45.3% | 22.9% → 22.9% | 1.21 (1.00–1.45) | 1.09 (0.98–1.21) |
| 20:00–22:59 | 41.6% → 41.2% | 40.7% → 39.6% | 63.0% → 64.8% | 1.03 (0.85–1.24) | 0.90 (0.82–0.99) |

## Weekend-night hour profile, % of pedestrian casualties

| | 20 | 21 | 22 | 23 | 00 | 01 | 02 | 03 | 04 | 05 | n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| England and Wales, before | 15.6 | 13.0 | 13.0 | 16.4 | 12.5 | 10.6 | 12.4 | 4.4 | 1.4 | 0.6 | 9,224 |
| England and Wales, after | 14.7 | 13.6 | 12.8 | 14.9 | 13.5 | 11.3 | 9.3 | 6.0 | 2.7 | 1.2 | 7,978 |
| Scotland, before | 14.6 | 12.8 | 13.4 | 11.4 | 16.0 | 12.9 | 8.0 | 9.1 | 1.1 | 0.8 | 1,009 |
| Scotland, after | 14.5 | 12.5 | 12.6 | 15.1 | 13.9 | 12.9 | 7.9 | 7.7 | 2.2 | 0.7 | 1,000 |
| England and Wales, 2015–2025 | 18.2 | 14.6 | 15.1 | 13.6 | 11.4 | 9.0 | 6.8 | 5.4 | 3.4 | 2.5 | 15,725 |
| England and Wales weekday, 2015–2025 | 29.2 | 20.7 | 16.7 | 10.4 | 7.0 | 3.8 | 2.9 | 2.7 | 2.5 | 4.1 | 13,990 |

## Checks after the primary result

England and Wales weekend-night shares by year from 24 November:

| Year | 23:00 | 02:00 | 03:00–05:59 |
|---|---:|---:|---:|
| 1999/2000 | 18.4% | 10.4% | 6.1% |
| 2000/2001 | 17.7% | 10.6% | 6.3% |
| 2001/2002 | 17.5% | 12.0% | 5.5% |
| 2002/2003 | 17.6% | 13.2% | 6.1% |
| 2003/2004 | 15.7% | 11.6% | 6.6% |
| 2004/2005 | 15.9% | 12.6% | 6.4% |
| 2005/2006 | 15.6% | 9.2% | 8.4% |
| 2006/2007 | 14.6% | 9.2% | 9.8% |
| 2007/2008 | 14.4% | 9.6% | 11.4% |
| 2008/2009 | 14.1% | 9.8% | 10.8% |
| 2009/2010 | 14.6% | 7.8% | 13.6% |
| 2010/2011 | 13.3% | 8.9% | 13.5% |

The 23:00 share falls smoothly from 19.3% in 1998/99 with no break at 2005. The 02:00 and
03:00–05:59 shares step at 2005. As contrasts over the same windows:

| Share | England and Wales weekend | Scotland weekend | England and Wales weekday | E&W over Scotland | E&W weekend over weekday |
|---|---|---|---|---|---|
| 02:00 hour | 12.4% → 9.3% | 8.0% → 7.9% | 5.5% → 4.2% | 0.74 (0.53–1.03) | 0.97 (0.80–1.17) |
| 03:00–05:59 | 6.4% → 9.8% | 11.0% → 10.6% | 4.7% → 6.3% | 1.67 (1.23–2.26) | 1.17 (0.96–1.41) |

## Defects noticed

- **The primary result rests on Scotland.** England and Wales's 23:00 share fell no more than
  its weekday share and followed a trend begun years earlier; the contrast is driven by
  Scotland's share rising from 11.4% to 15.1% on about a thousand casualties a window.
- **The 02:00 and 03:00–05:59 tests were chosen after the profile was seen.**
- **Casualties are not footfall.** Hour shares mix how many walk with how risky each hour is,
  including drink and darkness.
- **Recorded times are rounded** by attending officers, so pulses within an hour are lost and
  neighbouring hours can borrow from each other.
- **Night-time weekday casualties also shifted later**, so not all of the change is weekend
  closing; the weekday nights are an imperfect control, since the Act changed their hours too.
