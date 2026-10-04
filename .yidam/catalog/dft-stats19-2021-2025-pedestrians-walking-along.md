---
name: "Department for Transport — road safety open data (STATS19), collision and casualty files 2021–2025, pedestrians walking along the carriageway facing traffic or with their back to it"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, whose movement was coded as walking along in the carriageway facing traffic or back to traffic; severity, by urban or rural area, speed limit and light condition, with the recorded pedestrian location, against all pedestrian casualties."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: collision file, last 5 years, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-last-5-years.csv
    description: casualty file, last 5 years, as read
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision and casualty files for the
last 5 years; the same release as
[pedestrian location](dft-stats19-2021-2025-pedestrian-location.md).

## What was read

Every casualty row with `casualty_type` 0 "Pedestrian": its `pedestrian_movement`,
`pedestrian_location`, `casualty_severity` and `age_band_of_casualty`, joined by
`collision_index` to the collision's `urban_or_rural_area`, `speed_limit`, `light_conditions`
and `collision_year`. Counts are this catalog's own tally.

Code labels, from the data guide, sheet `2024_code_list`: `pedestrian_movement` 7 "Walking
along in carriageway, facing traffic", 8 "Walking along in carriageway, back to traffic".
`pedestrian_location` 6 "On footway or verge", 8 "In centre of carriageway - not on refuge,
island or central reservation", 9 "In carriageway, not crossing", 10 "Unknown or other".
`light_conditions` 6 "Darkness - no lighting". `urban_or_rural_area` 1 "Urban", 2 "Rural".
`casualty_severity` 1 "Fatal", 2 "Serious", 3 "Slight".

## Pedestrian casualties walking along the carriageway

| | Facing traffic (7) | Back to traffic (8) | All pedestrians |
|---|---:|---:|---:|
| Casualties | 2,854 | 2,686 | 94,398 |
| Fatal / serious / slight | 68 / 827 / 1,959 | 92 / 742 / 1,852 | 1,924 / 27,168 / 65,306 |
| Rural / urban | 766 / 2,088 | 1,022 / 1,664 | 11,794 / 82,596 |
| Speed limit 50, 60 or 70 mph | 323 | 474 | 3,143 |
| Darkness, no lighting | 190 | 313 | 1,927 |

By year, 2021 to 2025: facing traffic 476, 485, 590, 564, 739; back to traffic 456, 530, 580,
539, 581.

Severity within strata:

| Stratum | Facing: casualties | fatal | serious | Back: casualties | fatal | serious |
|---|---:|---:|---:|---:|---:|---:|
| Rural | 766 | 50 | 196 | 1,022 | 67 | 285 |
| Urban | 2,088 | 18 | 631 | 1,664 | 25 | 457 |
| 50, 60 or 70 mph | 323 | 42 | 95 | 474 | 60 | 161 |
| 20, 30 or 40 mph | 2,531 | 26 | 732 | 2,212 | 32 | 581 |
| Darkness, no lighting | 190 | 32 | 69 | 313 | 52 | 127 |

Recorded pedestrian location for these casualties: facing traffic — in carriageway, not
crossing 1,262; centre of carriageway 836; footway or verge 483; unknown or other 228; other
codes 45. Back to traffic — in carriageway, not crossing 1,411; footway or verge 663; centre of
carriageway 390; unknown or other 189; other codes 33.

## Direction by light, within area and speed limit

A later reading split the same casualties by `light_conditions` 1 "Daylight", 4 "Darkness -
lights lit" and 6 "Darkness - no lighting" (codes 5 and 7, lights unlit or unknown, left out),
within `urban_or_rural_area` × speed limit 50, 60 or 70 mph or not. Facing traffic / back to
traffic:

| Stratum | Daylight | Darkness, lit | Darkness, no lighting |
|---|---|---|---|
| Urban, up to 40 mph | 1,460 / 1,195 | 513 / 358 | 32 / 29 |
| Urban, 50 mph and over | 7 / 9 | 5 / 4 | 6 / 13 |
| Rural, up to 40 mph | 346 / 442 | 64 / 56 | 39 / 64 |
| Rural, 50 mph and over | 178 / 217 | 9 / 9 | 113 / 207 |
| All four | 1,991 / 1,863 | 591 / 427 | 190 / 313 |

The reader computed the odds that a casualty had their back to traffic rather than facing it,
in each light against daylight, crude (Woolf interval) and Mantel–Haenszel over the four
strata (Robins–Breslow–Greenland 95% interval):
- No lighting against daylight: crude 1.76 (1.45–2.13); stratified 1.37 (1.10–1.70).
- Lit against daylight: crude 0.77 (0.67–0.89); stratified 0.83 (0.72–0.95).

## Defects noticed

- **No exposure.** Nothing counts people walking in the road, or which way they face. These
  compare casualties, not risks.
- **No footway presence.** The files do not say whether the road had a footway the pedestrian
  could have used.
- **Location and movement disagree.** 1,146 of these casualties are coded as walking along in
  the carriageway while their location is "On footway or verge"; and 1,226 are placed in the centre of the carriageway. The movement code may be read loosely.
- **The officer's account.** The direction faced is reconstructed after the event, often from
  the driver's or witnesses' account.
- **Driving side.** In Great Britain traffic keeps left, so facing traffic means walking on the
  right-hand edge of the road, facing the nearest lane.
