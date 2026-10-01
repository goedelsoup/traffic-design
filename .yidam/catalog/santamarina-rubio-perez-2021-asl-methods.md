---
name: "Santamariña-Rubio & Pérez 2021 — Choosing a count model to evaluate Barcelona's advanced stop lines for motorcycles"
description: "Methods paper selecting a Poisson-lognormal mixed model for a before-after study with comparison zones of 35 advanced stop lines for motorcycles and mopeds installed at Barcelona crosswalks in 2009, using injury collisions 2002–2014. Read in full from Europe PMC, with the supplementary model output."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8374264/fullTextXML
    description: Europe PMC full text (PMC8374264), CC BY-NC-ND 4.0, as read
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8374264/supplementaryFiles
    description: supplementary material (mmc1.docx), whose two images print the final model's R output
  - kind: url
    value: https://doi.org/10.1016/j.mex.2021.101267
    description: publisher DOI
---

E. Santamariña-Rubio and K. Pérez, "Methods to evaluate the effectiveness of advanced stop
lines for motorcycles in improving road safety." *MethodsX* 8 (2021) 101267. Authors, title,
journal, volume, article number and year are from Crossref.

**What was read:**
- **The device** (Introduction): "An ASL is a 4-meter grid painted immediately before the
  crosswalk, with vertical signalling, so that two-wheeled vehicles wait at the stop lights in
  front of the cars." 35 crosswalks adapted in 2009 and 16 more areas in 2010–2011.
- **The data used here** (Method validation, A): only "those of the 35 ASLs implemented in 2009
  (phase I)", the crosswalk and following intersection, and only the number of collisions;
  years 2002–2014, pre-period 2002–2009, post-period 2010–2014; comparison (non-ASL) zones;
  covariates average daily traffic, carriageway width, number of lanes, service streets and
  bus lanes.
- **Overdispersion** (B): mean collisions per area-year 4.8 (ASL) and 3.4 (comparison),
  variance 21.6 and 15.2.
- **Table 1**: AIC from 4,558.00 (Poisson) to 4,073.50 (Poisson-lognormal); adding area as a
  random factor took it to 3,662.2 (C).
- **Supplement, final model output** (glmer, Poisson, random intercepts for zone and
  observation; 910 observations, 70 zones): PeriodPost:Type_zoneASL estimate 0.044613, SE
  0.076964, z 0.580, p 0.56214. ADT 0.010622 (p 0.00481); trend −0.021790 (p 0.01957);
  N_service −0.454931 (p 0.01666).

**Defects noticed:**
- The paper is about model choice. Its validation uses part of the data of the substantive
  evaluation, Pérez & Santamariña-Rubio, *J Transp Health* 15 (2019), which is closed and was
  not read; the conclusions of that paper are not known here.
- The final model's coefficients appear only as an image of R output in the supplement; the
  text does not report the intervention effect.
- How comparison zones were chosen, and what share of the 70 zones are ASL zones, is not
  stated.
- No motorcycle volumes or stopping positions are reported, so whether riders used the
  boxes is not known from this paper.
