---
name: "Department for Transport STATS19 with Census 2001 and 2011 method of travel to work — change in cyclist and pedestrian casualties against change in cycling and walking to work, districts of England and Wales"
description: "Cyclist and pedestrian casualties in 2000–2002 and 2010–2012 in 348 local authority districts of England and Wales, set against residents cycling, walking and driving to work at the 2001 and 2011 censuses on the same boundaries; first-difference and cross-sectional exponents, with the primary model set before running."
type: dataset
obtained: true
retrieved: 2026-10-16
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-1979-latest-published-year.csv
    description: STATS19 collision file, 1979 to latest published year, read for year and district
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-1979-latest-published-year.csv
    description: STATS19 casualty file, read for casualty type
  - kind: url
    value: https://www.nomisweb.co.uk/api/v01/dataset/NM_1660_1.data.csv?date=latest&geography=TYPE464&measures=20100
    description: "Census 2001 table UV039, method of travel to work (resident population), districts on pre-April-2015 boundaries, from Nomis"
  - kind: url
    value: https://www.nomisweb.co.uk/api/v01/dataset/NM_576_1.data.csv?date=latest&geography=TYPE464&measures=20100
    description: "Census 2011 table QS703EW, method of travel to work (2001 specification), same boundaries, from Nomis"
---

Department for Transport, *Road safety open data*; Office for National Statistics, Census 2001
table UV039 and Census 2011 table QS703EW, both in the 2001 specification and both on Nomis's
"local authorities: district / unitary (prior to April 2015)" geography.

## What was read

- **Exposure.** Residents aged 16–74 whose main way to work was "Bicycle", "On foot" or
  "Driving a car or van", by district, at each census.
- **Casualties.** STATS19 casualties with `casualty_type` 1 "Cyclist" or 0 "Pedestrian",
  counted by the collision's `local_authority_ons_district`, in 2000–2002 and in 2010–2012.
  All 348 census district codes appear in STATS19.
- Counts are this catalog's own tally.

Across the 348 districts, cycle commuters rose from 650,977 to 741,383 while cyclist casualties
went from 52,489 to 52,977. Walking commuters rose from 2,364,633 to 2,596,907 while pedestrian
casualties fell from 107,780 to 71,230.

**Set before running:** across districts with at least 10 casualties in each window, ordinary
least squares of the change in log casualties on the change in log commuters by that mode and
the change in log car-driver commuters, with HC1 standard errors. The primary result is the
cyclist exponent; under 1 means casualties grew less than in proportion to cycling. Secondary:
pedestrians; the same weighted by the inverse variance of the casualty change; and the
cross-sectional exponent on 2010–2012 casualties and 2011 levels.

## Exponents

| Model | Cyclists (339 districts) | Pedestrians (341 districts) |
|---|---|---|
| **Change 2001→2011 (primary)** | **0.43 (0.34–0.52)** | 0.28 (0.10–0.46) |
| Change, weighted | 0.48 (0.40–0.56) | 0.04 (−0.20 to 0.28) |
| Cross-section, 2011 | 0.82 (0.76–0.88) | 1.18 (1.06–1.29) |

Car-driver term in the change model: cyclists −0.47 (−0.71 to −0.24); pedestrians −0.16
(−0.35 to 0.03). The change in log cycle commuters ran from −0.51 to 1.26, median −0.03.

## Checks after the primary result

| Subset | Cyclists | Pedestrians |
|---|---|---|
| No car-driver term | 0.52 (0.45–0.59) | 0.28 (0.10–0.46) |
| Districts where commuting changed by more than 0.15 in log | 0.45 (0.35–0.55), 137 | 0.27 (−0.09 to 0.63), 73 |
| Districts where it changed less | 0.32 (−0.13 to 0.76), 202 | 0.42 (0.09–0.75), 268 |
| London boroughs | 0.57 (0.42–0.72), 33 | 0.00 (−0.28 to 0.29), 33 |
| Outside London | 0.43 (0.30–0.56), 306 | 0.39 (0.18–0.60), 308 |

If small changes were mostly noise, the exponent would be pulled towards 0 most where changes
are small, and the large-change districts would sit nearer the truth. Their exponent, 0.45, is
close to the whole sample.

## Defects noticed

- **Commuting is not all cycling or walking.** The census counts the main mode to work of
  residents; trips for other purposes, by visitors, and the walk legs of public transport
  trips are missing. For walking this proxy is especially weak, and pedestrian casualties fell
  by a third while walking to work rose.
- **Residence, not road.** Commuters are counted where they live; casualties where the
  collision was.
- **Time-varying confounding is not removed.** A district that built cycle routes, cut speeds
  or changed policing between the censuses could see both more cycling and fewer casualties
  per cyclist.
- **The car-driver term has an implausible sign** for a pure exposure measure, which suggests
  it carries district change other than motor traffic.
- **Two time points, two windows.** No year-by-year path; casualty windows of three years
  around each census.
