---
name: "Department for Transport — road safety open data (STATS19), 1979 to latest year files, collisions after midnight in highway authorities that switched street lights off part-night"
description: "Police-recorded injury collisions in darkness in Great Britain, 2005–2025, by highway authority and hour; authorities whose post-midnight collisions began to be coded 'lights unlit' taken as adopting part-night lighting; a difference-in-differences of post-midnight against evening collisions, before and after, against authorities that did not."
type: dataset
obtained: true
retrieved: 2026-10-15
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-1979-latest-published-year.csv
    description: collision file, 1979 to latest published year, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-1979-latest-published-year.csv
    description: casualty file, 1979 to latest published year, read for pedestrian involvement
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision and casualty files from 1979
to the latest published year; the same download as
[pedestrians by sun and heading, 1999–2025](dft-stats19-1999-2025-pedestrians-low-sun.md).

## What was read

Collisions from 1999 with `light_conditions` 4 "Darkness - lights lit", 5 "Darkness - lights
unlit", 6 "Darkness - no lighting" or 7 "Darkness - lighting unknown", with `time`,
`collision_year`, `local_authority_highway` and `collision_severity`. A collision counts as
involving a pedestrian if any casualty row for it has `casualty_class` 3. "Late" is 00:00–05:59
and "evening" 18:00–23:59. Counts are this catalog's own tally.

No list of which councils switched lights off, or when, was read. The reader inferred it
from the data: the share of late collisions in darkness (codes 4–6) coded 5 "lights unlit".

**Set before any collision counts were compared:**

- **Treated:** a highway authority with at least 20 late dark collisions in 2005–2009, no more
  than 3% of them coded unlit, and then at least 10% coded unlit, on at least 10 late
  collisions, in two consecutive years between 2010 and 2020. The first of those years is
  its treatment year.
- **Control:** an authority whose late unlit share never exceeded 5% in any year 2005–2020,
  with at least 20 late dark collisions in 2005–2009.
- **Outcome:** late against evening dark collisions, in the five years from the treatment year
  against the five before. The same calendar years are taken for every control authority. The
  result is the treated change over the control change, with a Poisson interval from the
  treated counts only.
- **Primary:** all collisions. **Secondary:** collisions involving a pedestrian, and fatal or
  serious collisions.

## Which authorities

The rule picked four: E06000024 (North Somerset) from 2011, E10000029 (Suffolk) from 2013,
E10000012 (Essex) from 2014 and E08000037 (Gateshead) from 2019. There were 73 controls. Authority names are the data guide's labels for
`local_authority_highway`.
In Essex, late unlit codes went from 0–4 a year out of 133–223 in 2005–2013 to 35 of 157 in
2014. In the five years from each treatment year, 176 of 1,119 late dark collisions in the four
were coded unlit (16%): 19% in North Somerset, 14% in Suffolk, 17% in Essex and 8% in
Gateshead.

## Late against evening, before and after

| Outcome | Treated, late / evening: before → after | Treated change | Control change | Difference-in-differences |
|---|---|---|---|---|
| All collisions | 1,380 / 4,327 → 1,184 / 3,759 | ×0.988 | ×0.948 | 1.04 (0.95–1.14) |
| Involving a pedestrian | 172 / 540 → 150 / 500 | ×0.942 | ×0.879 | 1.07 (0.83–1.38) |
| Fatal or serious | 333 / 812 → 361 / 895 | ×0.984 | ×0.919 | 1.07 (0.90–1.28) |
| Pedestrian, fatal or serious | 65 / 164 → 76 / 182 | ×1.054 | ×0.868 | 1.21 (0.82–1.80) |

By year from treatment, the treated late-to-evening ratio over the control's, all
collisions: −5 0.96, −4 0.98, −3 0.91, −2 1.07, −1 0.97, 0 0.89, +1 1.00, +2 1.04, +3 1.13,
+4 1.05.

## A looser rule

Looked at after the primary result: pre-period unlit share up to 5%, and at least 8% in any
two years 2010–2020. That rule picked 25 authorities, among them Hertfordshire (E10000015)
from 2012, Warwickshire (E10000031) from 2013 and Lincolnshire (E10000019) from 2017. Against
the same controls: all collisions 1.01 (0.96–1.05), 5,499 / 16,962 → 4,361 / 14,113;
involving a pedestrian 1.02 (0.90–1.16); fatal or serious 1.02 (0.93–1.12).

## Defects noticed

- **Treatment is inferred from a light code.** Officers may have begun coding "unlit" later
  than lights went off, or code it unevenly; a council that dimmed rather than switched off
  would not show. Authorities that adopted part-night lighting may sit among the controls.
- **Most late collisions stayed on lit roads.** Part-night schemes usually left main roads
  lit, and only about a sixth of late dark collisions in the treated authorities were coded
  unlit after the change. An effect confined to the switched-off roads is diluted
  accordingly.
- **Authority boundaries changed.** Unitary reorganisations (2009, 2019–2023) created and
  removed codes; an authority missing from part of a window contributes zero there.
- **The control interval is ignored.** Control counts are large, but the interval is
  narrower than a full one would be.
- **Gateshead's window runs into 2020–2023,** when night traffic fell; the controls share the
  same years.
- **No exposure.** Night traffic and walking by authority are not in the data; the evening
  hours stand in for them.
