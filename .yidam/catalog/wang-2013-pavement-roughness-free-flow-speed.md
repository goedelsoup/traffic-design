---
name: "Wang, Harvey, Lea & Kim 2013 — Impact of Pavement Roughness on Vehicle Free-Flow Speed"
description: "UC Pavement Research Center technical memorandum for Caltrans (UCPRC-TM-2013-04, also UCD-ITS-RR-13-51). Linear regression of free-flow speed at PeMS loop detectors on California freeways, 2000–2011, against IRI and lane, lanes, district, day and gasoline price; with a review of older roughness–speed studies. Read whole from the UC Davis ITS PDF."
type: report
obtained: true
retrieved: 2026-11-27
ttl_days: 1825
location:
  - kind: url
    value: https://itspubs.ucdavis.edu/download_pdf.php?id=2407
    description: "UC Davis ITS publications PDF, 1.85 MB; read whole as extracted text"
  - kind: identifier
    value: "ucprc:UCPRC-TM-2013-04"
    description: "Technical memorandum number; also research report UCD-ITS-RR-13-51, FHWA No. CA152376A, July 2013"
---

Ting Wang, John T. Harvey, Jeremy D. Lea and Changmo Kim, *Impact of Pavement Roughness on
Vehicle Free-Flow Speed*, University of California Pavement Research Center for the
California Department of Transportation, July 2013. No open licence was found in the text
read, so this entry paraphrases and quotes only short phrases.

## What was read

- **Question** (Abstract): whether drivers go faster on smoother pavement, which would offset
  part of the fuel saving from lower rolling resistance after resurfacing.
- **Data** (Section 2): Caltrans pavement IRI records matched to PeMS loop-detector stations,
  hourly speed 11 a.m.–1 p.m. on the IRI measurement date. Kept only hours under 1,300
  vehicles per lane per hour and over 45 mph, and only restricted-access roads (freeways),
  urban and rural. About 10,000 observations in the statewide model.
- **Range of roughness** (Section 2): 90% of records had IRI of 3 m/km or lower, and 90% of
  locations an IRI change of under 2 m/km across the period. The authors restrict their
  conclusion to that range.
- **Statewide model** (Table 3.1): IRI coefficient −0.303 mph per m/km (std. error 0.074,
  p < 0.001), adjusted R² 0.48. Lane position, number of lanes, district and weekend each
  moved speed far more than IRI. The text gives this as about 0.48 km/h per m/km.
- **Trucks** (Section 3.1): PeMS does not separate cars from trucks. Splitting at 10% truck
  share gave an IRI coefficient of −0.142 on low-truck segments and −0.916 on high-truck
  segments.
- **Regional Interstate subsets** (Tables 3.3–3.8):
  - Southern California: −0.428, adjusted R² 0.73.
  - Northern California: positive, about +0.33 mph per m/km, which the authors call
    counterintuitive and put down to omitted factors.
  - Central California (I-5): not significant.
  Across subsets a 1 m/km change moved free-flow speed by under 0.5 mph. The common IRI range
  of 1–4 m/km spanned about 1.5 mph.
- **Earlier studies, as reviewed** (Section 1.2): these are the authors' summaries, not
  read at first hand here.
  - Karan et al. 1976, 72 Ontario highway sites: speed fell about 3.1 km/h from IRI 1 to 2
    and 1.8 km/h from 2 to 3, as the authors re-derived it.
  - Cooper et al. 1980 (TRRL), three UK sites resurfaced: speed rose by up to 2.6 km/h where
    the old profile was rough, and not at all where it was smooth; macrotexture had no effect.
  - HDM-III/HDM-4 roughness-limiting speed: roughness becomes the binding constraint only
    above about IRI 6 m/km.
  - Chandra 2004, Indian two-lane roads with IRI 2–7 m/km: free-flow speed fell
    significantly with roughness.
- **Conclusion** (Section 4): roughness has a "very small impact" on freeway free-flow speed
  in this range. The result "cannot be generalized to very rough roads".

## Defects

- Freeways only, mostly smooth. Nothing here covers potholes, broken edges or a single defect
  on an otherwise sound road, which is what a police-recorded "defective road surface" is.
- Hourly detector averages across all vehicles, so a driver slowing for one defect, and car
  against truck, cannot be seen.
- Cross-sectional: speed and roughness are compared across places and years, not before and
  after a single treatment, though the data include post-treatment records.
- The abstract and conclusion say 0.48–0.64 km/h (0.3–0.4 mph) per m/km, but the Southern
  California coefficient, −0.428 mph, is 0.69 km/h. The upper figure does not match a table
  exactly.
- Explanatory power is modest (adjusted R² 0.45–0.73); ramp and interchange density, which
  the HCM treats as major, were not available.
