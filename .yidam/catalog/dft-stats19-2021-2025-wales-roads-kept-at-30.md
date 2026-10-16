---
name: "Department for Transport STATS19, Welsh local authorities 2021–2025 — share of casualties on 20 and 30 mph roads that were on roads coded 30 mph after the 20 mph default, and the casualty fall by authority"
description: "For each of the 22 Welsh authorities, the share of casualties on roads coded 20 or 30 mph whose road was coded 30 mph, by half-year from October 2023 to December 2025, as a stand-in for lit roads kept at or returned to 30 mph; and a weighted regression across authorities of the casualty fall on that share, with the primary model set before running."
type: dataset
obtained: true
retrieved: 2026-10-16
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-1979-latest-published-year.csv
    description: STATS19 collision file, read for date, local authority and speed limit
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-1979-latest-published-year.csv
    description: STATS19 casualty file, read for casualty class
---

Department for Transport, *Road safety open data*. Authority names are from the Nomis
district list used in [the safety-in-numbers tally](dft-stats19-census-2001-2011-safety-in-numbers.md).

## What was read

- Every casualty in a collision whose `local_authority_ons_district` begins W, 2019–2025:
  22,979 collisions and 30,726 casualties.
- **Low roads** are those coded 20 or 30 mph, which before 17 September 2023 were almost all
  30 mph. **High roads** are those coded 40 mph and over.
- **Return share** is the share of an authority's casualties on low roads whose road was coded
  30 mph, after the default changed. It stands in for the lit roads kept at or returned to
  30 mph, weighted by where people were hurt.
- **Before** is October 2021 to August 2023, scaled to a year. **After** is October 2023 to
  September 2025, as a yearly mean. September 2023 is left out, as in
  [the Wales and England tally](dft-stats19-2021-2025-wales-england-casualties.md).
- Counts are this catalog's own tally.

**Set before running:** the return share by half-year (October–March, April–September) per
authority. Across the 22 authorities, weighted least squares of log(after/before) casualties
on low roads on the return share over the whole after period, with weights 1/(1/a + 1/b) and
HC1 errors. A positive slope means authorities that kept more roads at 30 saw smaller falls.
Primary: all casualties. Secondary: pedestrians; and the same with the authority's
log(after/before) on high roads as a covariate.

## Return share by half-year, and the fall on low roads

| Authority | Oct 23 | Apr 24 | Oct 24 | Apr 25 | Oct–Dec 25 | Whole after | Low roads, a year, before → after | Ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Blaenau Gwent | 21% | 22% | 44% | 21% | 24% | 28.3% | 53.2 → 46.0 | 0.86 |
| Bridgend | 40% | 28% | 18% | 38% | 36% | 29.0% | 81.4 → 46.5 | 0.57 |
| Caerphilly | 38% | 32% | 16% | 13% | 12% | 25.3% | 140.3 → 126.5 | 0.90 |
| Cardiff | 14% | 16% | 25% | 20% | 18% | 18.6% | 290.1 → 250.5 | 0.86 |
| Carmarthenshire | 29% | 51% | 42% | 40% | 42% | 40.6% | 183.1 → 186.0 | 1.02 |
| Ceredigion | 35% | 28% | 0% | 31% | 30% | 27.0% | 54.3 → 50.0 | 0.92 |
| Conwy | 31% | 21% | 12% | 26% | 12% | 24.2% | 114.3 → 64.0 | 0.56 |
| Denbighshire | 25% | 3% | 6% | 5% | 0% | 8.8% | 110.6 → 57.0 | 0.52 |
| Flintshire | 46% | 13% | 4% | 3% | 10% | 21.6% | 123.1 → 69.5 | 0.56 |
| Gwynedd | 55% | 14% | 12% | 15% | 0% | 22.8% | 83.0 → 46.0 | 0.55 |
| Isle of Anglesey | 44% | 0% | 0% | 0% | 0% | 11.4% | 37.6 → 17.5 | 0.47 |
| Merthyr Tydfil | 56% | 21% | 13% | 8% | 14% | 20.7% | 37.6 → 29.0 | 0.77 |
| Monmouthshire | 8% | 17% | 23% | 29% | 17% | 20.0% | 37.6 → 37.5 | 1.00 |
| Neath Port Talbot | 21% | 32% | 47% | 16% | 0% | 27.0% | 59.0 → 50.0 | 0.85 |
| Newport | 20% | 28% | 16% | 12% | 12% | 19.1% | 139.3 → 120.5 | 0.87 |
| Pembrokeshire | 18% | 35% | 27% | 26% | 47% | 27.2% | 110.1 → 92.0 | 0.84 |
| Powys | 46% | 33% | 29% | 56% | 24% | 38.8% | 91.8 → 80.0 | 0.87 |
| Rhondda Cynon Taff | 36% | 27% | 12% | 16% | 35% | 24.0% | 161.2 → 114.5 | 0.71 |
| Swansea | 51% | 35% | 53% | 29% | 48% | 42.7% | 146.6 → 119.5 | 0.82 |
| Torfaen | 44% | 43% | 28% | 29% | 26% | 35.4% | 68.9 → 56.5 | 0.82 |
| Vale of Glamorgan | 19% | 42% | 30% | 29% | 25% | 30.2% | 76.7 → 79.5 | 1.04 |
| Wrexham | 38% | 8% | 8% | 9% | 8% | 17.8% | 122.6 → 73.0 | 0.60 |
| **Wales** | 30.9% | 27.7% | 25.0% | 23.2% | 23.7% | | | |

## Across authorities

Change in log(after/before) on low roads per 10 percentage points of return share:

| Model | Slope per 10 points | Ratio at 0% |
|---|---|---:|
| **All casualties (primary)** | **+0.117 (+0.025 to +0.210)** | 0.57 |
| Pedestrians | +0.098 (−0.004 to +0.201) | 0.61 |
| All casualties, high-road change as covariate | +0.069 (+0.003 to +0.134) | 0.64 |

## Checks after the primary result

The return share and the after count share casualties on 30 mph roads, so chance in one
moves the other. A split sample takes the share from one year and the outcome from the other.

| Share from | Outcome from | All casualties | Pedestrians |
|---|---|---|---|
| Oct 2024–Sep 2025 | Oct 2023–Sep 2024 | +0.083 (+0.027 to +0.140) | +0.111 (+0.019 to +0.202) |
| Oct 2023–Sep 2024 | Oct 2024–Sep 2025 | +0.038 (−0.084 to +0.160) | +0.019 (−0.147 to +0.186) |

An authority's return share in the first year correlated with its share in the second at only
0.39.

## Defects noticed

- **A stand-in for road length.** The share counts casualties, not kilometres, so a few busy
  roads kept at 30 weigh more than many quiet ones.
- **Coding lag.** The first half-year's high shares, up to 56%, may partly be officers still
  coding the old limit. The Welsh share fell over two years rather than rising.
- **Shared terms.** The share and the after count both include casualties on 30 mph roads, so
  noise in either couples them. The direction of the resulting bias is not fixed.
- **Twenty-two units.** Authorities differ in many ways besides how many roads they kept.
- **Oct–Dec 2025 is a quarter, not a half-year.**
