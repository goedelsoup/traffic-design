---
name: "Burford et al. 2026 — Where older pedestrians are killed: a US location-based case–control study"
description: "Nationwide case–control study of 10,529 US pedestrian fatality locations in 2017–2018 against 21,058 matched control locations, relating the density of health services, pharmacies, senior and community centres, libraries and residential care within 1 km to the age of the person killed. Read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12774300/fullTextXML
    description: Europe PMC full text (PMC12774300), CC BY-NC-ND 4.0, as read
  - kind: url
    value: https://doi.org/10.1111/jgs.70198
    description: publisher DOI
---

K. G. Burford, K. M. Neckerman, J. W. Quinn, M. D. M. Bader, G. S. Lovasi, S. J. Mooney,
N. G. Itzkowitz, D. Kinsey and A. G. Rundle, "Where Do Older Pedestrians Experience a Risk
of Being Killed in a Motor Vehicle Crash?" *Journal of the American Geriatrics Society*
74(1) (2026) 132–142, published online 20 November 2025. Authors, title, journal, volume,
issue, pages and dates are from Crossref.

**What was read:**
- **Design** (2.1): case locations are the intersections, road segments and ramp segments
  in 380 US Metropolitan Statistical Areas where a pedestrian was killed from 1 January 2017
  to 31 December 2018, from FARS. Two controls per case are drawn by incidence density
  sampling, matched on county, roadway type (segment, intersection, ramp) and county quintile
  of tract population density.
- **Exposures** (2.2.1): density per km² within a 1 km radial buffer of "older adult walkable
  destinations" (senior centres, community centres, libraries, pharmacies,
  healthcare/hospital/health services) and of residential facilities (assisted living,
  continuing care retirement communities, skilled nursing facilities), from the National
  Establishment Time Series.
- **Covariates** (2.3): no pedestrian counts; "As pedestrian count data and pedestrian
  traffic estimation models are not available in many areas", walkability proxies are used
  instead — retail density, intersection density, population density — plus older-adult
  residential population, median household income and road classification.
- **Table 1**: 10,529 cases, mean age 48 (SD 20); <50 5,291 (51%), 50–64 3,010 (29%), 65+
  2,127 (20%); male 7,295 (70%); 46% killed 08:00–21:00. Road classification of case
  locations: primary road or ramp 14.5%, secondary 35.5%, local 49.6%; of control locations
  3.2%, 5.5% and 90.9%.
- **Table 2, models 2a–2d** (adjusted): odds ratio by quartile of older-adult destination
  density against Q1 (0–0.64 per km²). Age 65+: Q2 1.61 (1.26–2.06), Q3 2.58 (1.99–3.34), Q4
  3.44 (2.61–4.52). Age <50: Q2 1.09 (0.94–1.27), Q3 1.10 (0.93–1.29), Q4 1.10 (0.91–1.32).
  Age 50–64: Q4 2.04 (1.62–2.58). Q4 is 8.60–823.36 per km².
- **Table 2, models 3a–3d** (adding older-adult resident counts): 65+ Q4 2.86 (2.15–3.79).
- **Table 3, models 2b–2d**: above-median residential facility density against none, 50–64
  1.29 (1.10–1.51), 65+ 1.64 (1.38–1.95), <50 1.04 (0.91–1.19).
- **Sensitivity** (Results): the dose–response "was not evident for older adult age groups
  when walkable destinations and covariates were all measured for 500-m buffers".
- **Discussion**: explanations offered are that destinations such as hospitals draw adults
  "with underlying health conditions", and that more older adults may live or drive nearby;
  residual confounding is possible.
- **Limitations** (6): "Pedestrian volume is likely to be a key determinant of pedestrian
  fatalities"; "it is possible that these analyses do not fully adjust for pedestrian
  volume." Findings may not generalise to non-metropolitan areas.

**Defects noticed:**
- With no pedestrian counts, the design cannot separate more older people walking there
  from each older walker being at more risk there. The authors acknowledge this.
- The abstract gives the 65+ Q4 interval as 2.61–4.52 and the Results text as 2.61–4.50;
  Table 2 reads 4.52.
- The Results say the pattern "remained consistent" after adjusting for older-adult
  residents, but the 65+ Q4 estimate fell from 3.44 to 2.86.
- The Table 2 note says models 3a–3d use "the same covariates as model 1" plus resident
  counts, yet their estimates track models 2a–2d; model 2 is probably meant.
- The Figure 2 caption refers to "the case location depicted in Figure 2", itself.
- The 500 m result undercuts the 1 km one, and the scale is the authors' choice.
- Supplementary Tables S1–S9 were not read.
