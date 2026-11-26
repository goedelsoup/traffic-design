---
name: "Wang 2006 — Operating Speed Models for Low Speed Urban Environments Based on In-Vehicle GPS Data"
description: "PhD dissertation, Georgia Institute of Technology (advisor Karen Dixon). Second-by-second GPS speeds from over 200 randomly recruited Atlanta drivers on 29 urban corridors posted 30–40 mph, with lanes 2.8–4.6 m wide, some kerbed and some not. Mixed-effects models of 85th-percentile cruising speed on tangents and curves. Read from the Georgia Tech repository PDF for its data, Tables 5-2, 5-3, 7-2, 7-3, 7-6, 7-9 and 7-10, and its conclusions."
type: report
obtained: true
retrieved: 2026-11-26
ttl_days: 1825
location:
  - kind: url
    value: https://repository.gatech.edu/server/api/core/bitstreams/88de2bd1-184c-40e1-b9a8-fce9b45e4417/content
    description: "Georgia Tech SMARTech repository copy, extracted with pdftotext; chapters 5 and 7 and the conclusions read, the acceleration chapter not read"
  - kind: identifier
    value: "gatech-thesis:wang-jun-2006-05"
    description: "Georgia Institute of Technology PhD dissertation, May 2006; no DOI or handle was found in the text read, so this names the author and degree date"
---

Jun Wang, *Operating Speed Models for Low Speed Urban Environments Based on In-Vehicle GPS
Data*, PhD dissertation, School of Civil and Environmental Engineering, Georgia Institute of
Technology, May 2006. No licence statement was found in the text read. This entry paraphrases
and quotes only short phrases. Speeds are in km/h.

## What was read

- **Data** (chapter 5, Tables 5-2 and 5-3): in-vehicle GPS on over 200 personal vehicles of
  randomly recruited Atlanta drivers, on 29 corridors from local streets to principal
  arterials, posted 48–64 km/h. Lane widths ran 2.8–4.6 m. The edge was no shoulder with
  kerb and gutter, kerb only, or none. Sidewalks were 0–3 m wide, and parking and medians
  varied. Only free-flowing, off-peak speeds were modelled.
- **Each variable alone** (Table 7-2, tangents): lane width −1.99 per metre (p 0.0096), so
  wider lanes went with *lower* speeds; the author ties this to two-lane roads having the
  narrower lanes. Raised kerb +1.46 (p 0.011), sidewalk −5.06, on-street parking −7.07.
- **Final tangent model, limit left out** (Table 7-3, V85): number of lanes +10.39, kerb
  +4.82 (95% CI 3.09–6.55), sidewalk −6.82, parking −5.10, roadside object density and offset,
  driveway and T-intersection density, and land use. Lane width was not retained. ICC 0.349.
- **Tangent model, limit in** (Table 7-6): speed limit 1.12, kerb +2.78 (p 0.0012), sidewalk
  −5.42; parking −1.36 was no longer significant (p 0.214).
- **The author's reading of the kerb** (§7.2.2.3): drivers "drive faster on urban roads with
  raised curb than those without", possibly because the kerb separates the lane from trees
  and poles.
- **Curves** (Tables 7-9 and 7-10): alone, kerb −2.19 (p < 0.0001) and lane width −1.93 per
  metre. In the final curve model the kerb drops out, and lane width enters at +1.19 per metre
  (p 0.0023), so wider lanes go with higher speeds once the number of lanes is held. With the
  limit in, lane width and number of lanes are no longer significant (§7.3.1.1, conclusions).
- **Conclusions** (chapter 8): the variables that lose significance when the limit enters are
  "characteristics of the road functional classification".

## Defects

- Cross-sectional: corridors differ in class, frontage and limit, so the kerb and lane-width
  coefficients are associations, not effects of building a kerb or narrowing a lane.
- Lane width and number of lanes are entangled: the narrow lanes are on the two-lane roads.
- Table 7-2 gives a positive median coefficient while the text says medians go with lower
  speeds; the two were not reconciled.
- Atlanta only, 2004–2005 drivers, off-peak only.
