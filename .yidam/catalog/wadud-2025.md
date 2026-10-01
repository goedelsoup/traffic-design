---
name: Wadud 2025 — pedestrian casualty rates and injury severity for electric, hybrid and combustion-engine cars in Great Britain
description: "Casualty rates per billion vehicle-miles (STATS19 summary tables 2014–2023) and a binary logit of pedestrian injury severity (STATS19 microdata 2019–2022) for battery-electric, hybrid and internal-combustion cars and taxis; read in full."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://doi.org/10.1038/s41467-025-66463-8
    description: DOI; volume, article number, date and author confirmed with Crossref
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12690075/fullTextXML
    description: Europe PMC full-text XML (PMC12690075), as read; CC BY 4.0
---

Zia Wadud. "Comparing pedestrian safety between electric and internal combustion engine
vehicles." *Nature Communications* 16, 10824 (2025). Institute for Transport Studies,
University of Leeds. Places are given by section and table.

**Definitions (Methods)**
- EV: battery electric and fuel-cell cars. HEV: petrol and diesel hybrids and plug-in hybrids.
  ICEV: the rest. Cars include SUVs, taxis and private hire vehicles.
- Casualties of unknown propulsion type are "allocate[d] ... to the three propulsion types on a
  proportional basis" (Fig. 2).
- Exposure: DfT car traffic split by each type's share of the car parc, which assumes equal
  mileage per car; EV mileage per car is taken from the RAC Foundation's Green Fleet Index (MoT
  odometer readings).

**Casualty rates (Results; Table 1)**
- 2014–2023: 210,360 pedestrian casualties in Great Britain, 167,092 from cars, taxis or PHVs;
  HEVs 7,946 (4.76%), EVs 1,150 (0.69%).
- 2019–2023: 996 EV and 5,303 HEV pedestrian casualties out of 71,979. Rates per billion
  vehicle-miles: EV 57.82, HEV 120.14, ICEV 58.88.
- Rate ratios, negative binomial: EV–ICEV 0.99 (0.91–1.08), HEV–ICEV 2.04 (1.73–2.40), HEV–EV
  2.15 (1.71–2.71) in the text. In Table 1: EV–ICEV 0.989, HEV–ICEV 2.040, HEV–EV 2.195.
- Before 2019 the EV rate was higher than the ICEV rate in every year: ratios of 1.65–4.08,
  with very small EV exposure.

**Severity (Results; Table 2)**
- Binary logit, slight against serious or fatal, single-vehicle pedestrian collisions with
  cars and taxis, 2019–2022, N = 53,090; pseudo R² 0.073.
- EV (base ICEV) −0.021, not significant. HEV −0.261 (significant at 99%). Large SUV (SUV
  styling and engine over 2000 cc) +0.148.
- Speed limit (base 20 mph): 30 mph +0.106, 40 mph +0.570, 50 mph +0.932, 60 mph +0.622, 70 mph
  +1.427. Casualty aged over 75 (base 0–5) +1.200.

**AVAS (Discussion; Table 3)**
- New EV and HEV models were required to carry an acoustic vehicle alert system for driving
  below 12 mph from July 2019. Rates, 2014–2018 against 2019–2023: EV 137.19 → 57.82, HEV
  201.63 → 120.14, ICEV 73.57 → 58.88. NB ratios 0.421, 0.643 and 0.797. "While robust
  conclusions cannot be drawn here".

**Limitations as stated**
- HEVs are popular as taxis and private hire vehicles, driven "three to four times as much as a
  typical private car", so HEV exposure "may have been underestimated, so casualty rates were
  likely overestimated"; they are also driven more in urban areas.
- No vehicle speed in the data; speed limit and urban/rural are too correlated to use together.

**Problems noticed on reading**
- The text's HEV–EV ratio, 2.15, does not match Table 1's negative-binomial 2.195. The Poisson
  value, 2.078, matches 120.14 ÷ 57.82.
- The equal-mileage exposure assumption, which the author flags for HEVs, applies equally to
  ICEVs. The ICEV group mixes old and new cars, so the EV–ICEV comparison is also a comparison
  of fleet ages; the author attributes EV parity partly to newer safety equipment, which the
  data do not record.
