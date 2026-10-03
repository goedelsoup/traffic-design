---
name: "Belykh et al. 2021 — Emergence of the London Millennium Bridge instability without synchronisation"
description: "Review of reported crowd-induced lateral footbridge instabilities (Tables 1 and 2) plus asymptotic analysis and simulation of three walker models, arguing that walkers' balance control adds negative damping that triggers the instability and that footfall synchrony is a consequence; read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8664840/fullTextXML
    description: Europe PMC full text (PMC8664840), CC BY 4.0, as read
  - kind: url
    value: https://doi.org/10.1038/s41467-021-27568-y
    description: publisher DOI
---

I. Belykh, M. Bocian, A. R. Champneys, K. Daley, R. Jeter, J. H. G. Macdonald and A. McRobie,
"Emergence of the London Millennium Bridge instability without synchronisation." *Nature
Communications* 12 (2021) 7223, published 10 December 2021. Authors, title, journal, volume,
article number and date are from Crossref.

**What was read:**
- **Introduction**: the instability's "main features" are that "(1) bridges can exhibit large
  vibration amplitudes in more than one mode of vibration simultaneously, which need not be
  tuned to a particular walking frequency; (2) a critical number of pedestrians is required in
  order to cause an instability; (3) evidence of pedestrian footstep synchronisation is
  scant, with the most definitive study estimating only 20% of the crowd walked in time with
  the bridge motion; (4) engineering consultants Arup ... found that each pedestrian added, on
  average, effective negative damping; retrofitting additional dampers successfully cures the
  problem."
- **Observational evidence**: the list of footbridges "known to have developed lateral
  oscillation due to pedestrian motion runs to at least 30 separate examples". "We are not
  aware of any video footage that establishes that footfall synchrony occurred" on the
  Millennium Bridge. At the Clifton Suspension Bridge, crowds returning from a balloon
  festival excited "two lateral modes of vibration ... simultaneously ..., neither of which was
  tuned to the average walking frequency. Since then, the trust has stipulated that the bridge
  must remain closed to all pedestrians and other traffic at peak times during the balloon
  festival." The Brooklyn Bridge swayed under crowds in the 2003 blackout, when "packed
  shoulder to shoulder", and again during a 2011 protest and New Year's celebration.
- **Table 1** (bridges with scientific reports; bridge, year, length, frequency,
  observation, synchronisation evidence), among others:
  - London Millennium Bridge, 2000, 325 m, 0.5/0.8/1.0 Hz: "1.3–1.5 ped/m2; 1.86–2.45 m/s2
    max acceleration"; "No direct evidence".
  - Erlach Footbridge, 1972, 110 m, 1.12 Hz: "Strong response with 300–400 crossing
    pedestrians".
  - Toda Park Bridge, 1993, 179 m, 0.9 Hz: "≤2000 pedestrians (2.1 ped/m2)"; "≤20%
    synchronised pedestrians estimated from video analysis".
  - Lardal Footbridge, 2001, 0.83 Hz: ">1 m/s2 for 40 pedestrians".
  - Geneva Airport Footbridge, 2002, 94.5 m, 1.0 Hz: "“bordered on panic” while rapidly
    evacuating bridge".
  - Changi Mezzanine Bridge, 2002, 140 m, 0.9 Hz: "0.055 m (0.17 m/s2)".
  - Clifton Suspension Bridge, 2003, 214 m, 0.53/0.77 Hz: "1.1 ped/m2; max 0.2 m/s2";
    "Evidence of a lack of synchronisation".
  - Pedro e Inês Footbridge, 2006, 275 m, 0.91 Hz: "Abrupt amplitude increase once critical
    number of pedestrian reached; max 0.2 m/s2 for 73 ped and 1.2 m/s2 = 0.04 m for 145 ped".
- **Table 2** (cases without quantitative evidence), among others: Bassac River Bridge,
  Cambodia, 2010: "456 people died in stampede after panic caused by swaying of bridge filled
  with over 7000 pedestrians trying to reach popular water festival"; Alexandra Bridge,
  Ottawa, 2000: "Crowd due to firework display"; NEC Birmingham, 1990: oscillations of a 45 m
  bridge "linking exhibition centre to railway station after major events".
- **Analytical prediction**: each walker adds, on average, a damping increment σ̄; the
  critical crowd is N_crit = −c₀/σ̄, where c₀ is the bridge's own damping (Eq. 2).
- **Simulation results**: three inverted-pendulum walker models, parameters chosen from the
  Millennium Bridge's pre-reopening tests, in which "Up to N = 275 pedestrians were added
  individually at equally spaced time intervals"; simulated walkers were added every 20 s or
  10 s.
- **What σ̄ depends on** (a later reading). Each walker's contribution depends on "that
  pedestrian's stride frequency ω i as well as the vibration frequency Ω of the bridge"
  (Analytical prediction). "Any interaction between pedestrians other than indirectly through
  the bridge motion is ignored." (Simulation results.) "For all three models, we find the
  average value of σ ¯ to be mostly a function of the frequency ratio, being only a weak
  function of the pedestrian or bridge frequencies independently." (Results, Frequency
  dependence; Fig. 4 plots σ̄ and N_crit against Ω/ω̄.) In Model 3, leg switching "depends
  on the lateral motion of the centre of mass, rather than the forward walking speed"
  (Methods). Discussion: "inclusion of further features such as mode shapes and possible
  pedestrian-to-pedestrian interactions in dense crowds may lead to improved guidelines for
  bridge design. In particular, crowd congestion can cause footfall frequencies to enter into
  bands that are more likely to trigger instability".
- **Discussion**: designing against the instability by frequency avoidance is "potentially
  dangerous"; low-frequency bridges, near 0.4 Hz, are not safe from it; "Preventative measures
  such as tuned mass dampers are expensive, and there are incentives for arguing that they are
  not necessary; our work shows that this would be a dangerous path to take"; "there is no
  magic formula for certain lateral frequencies to avoid ... there is no substitute to ensuring
  that there is sufficient lateral damping in the bridge design."

**Defects noticed:**
- The field observations in Tables 1 and 2 are taken from the cited reports, not measured by
  the authors; Table 2's entries are anecdotal by the paper's own description, including the
  Bassac casualty figure.
- Table 1 gives the Changi Mezzanine Bridge as "0.055 m (0.17 m/s2)" at 0.9 Hz. A sinusoid of
  0.055 m at 0.9 Hz has a peak acceleration near 1.8 m/s², so one of the two figures is likely
  off by a factor of ten; 0.17 m/s² matches about 5.3 mm.
- The models are calibrated to one bridge's tests and checked against simulation, not against
  new field data; the authors call calibration and dense-crowd interactions future work.
- Supplementary Information and the cited field reports were not read.
