---
name: "Philp 2022 — Footfall archetypes: weekly and daily retail footfall by micro-location (Great Britain)"
description: "Wi-Fi probe counts of passing smartphones at 640 high-street sensors in 40 British retail centres, January 2017 to August 2018, clustered into three micro-location types whose weekday and weekly 5-minute footfall profiles differ in timing and peak. Read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8316544/fullTextXML
    description: Europe PMC full text (PMC8316544), CC BY 4.0, as read
  - kind: url
    value: https://doi.org/10.1007/s12061-021-09396-1
    description: publisher DOI
---

S. Philp, L. Dolega, A. Singleton and M. Green, "Archetypes of Footfall Context: Quantifying
Temporal Variations in Retail Footfall in relation to Micro-Location Characteristics."
*Applied Spatial Analysis and Policy* 15(1) (2022) 161–187, published online 28 July 2021.
Authors, title, journal, volume, issue, pages and dates are from Crossref.

**What was read:**
- **Counting method** (Methodology, Footfall Data): sensors "use probes from Wi-Fi enabled
  devices to estimate the number of smart phone devices passing by as a proxy for footfall".
  Non-phones and MAC addresses seen across several periods are filtered out; counts are
  aggregated to 5-minute intervals. The authors list the limits: not everyone carries a
  phone, low batteries and disabled Wi-Fi reduce detection, and MAC randomisation makes
  repeat counts harder to filter.
- **Sample** (Methodology): 640 sensors in 40 retail centres in Great Britain; 291 (45%) in
  London. The limitations put 52% in the Greater London region and note a bias to city
  centres and the south.
- **Clusters** (Results, Cluster Derivations): chain and comparison retail (CCR), 343 sensors
  (54%); business and independent (BI), 254 (40%), of which 212 are in London; value-oriented
  convenience retail (VOCR), 43 (7%).
- **Profiles** (Results, Cluster Footfall Signature and Magnitude; Table 2): data January
  2017–August 2018; sensors with under 75% of a year removed (12). Weekday maxima, in
  "people per 5 min": CCR 94–98 at 12:05; BI 106–121 at 17:10; VOCR 55–62 at 16:15–17:10.
  Saturday: CCR 116 at 13:05, BI 92 at 13:05, VOCR 60 at 13:25. Sunday: 86, 71 and 47.
  Weekly mean 37, 49 and 27; standard deviation 32, 31 and 19. BI has "three peaks at 8:00,
  12:00 and 17:00" on weekdays and keeps "over 25 people per 5 min until past 22:00".
- **Sunday** (Discussion): "in every cluster Sundays saw 26–32% less footfall compared to the
  other days of the week", which the authors attribute to six-hour Sunday opening for large
  stores.

**Defects noticed:**
- Table 2 and the text call the counts "people per 5 min", but they are filtered smartphone
  detections. The paper gives no calibration against manual counts.
- The three clusters total 640 sensors, although 12 were removed for short records and some
  outliers (for example three in Lymington) before clustering. Which sample each figure uses
  is not stated.
- The Sunday 26–32% figure cannot be checked from Table 2, which gives only maxima and a
  weekly mean.
- Sensor placement relative to footway width is not given, so no count can be turned into a
  flow per metre.
