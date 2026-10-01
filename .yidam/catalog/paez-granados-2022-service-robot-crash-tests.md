---
name: Paez-Granados and Billard 2022
description: Crash tests of a 60 kg and a 133 kg wheeled robot hitting a 3-year-old child dummy and an adult dummy at 1.0, 1.5 and 3.1 m/s, with injury probabilities by body part, falls to the ground, and a fitted head-impact model for mass, speed and hull material; read in full from Europe PMC.
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8960768/fullTextXML
    description: Europe PMC open-access full text, PMC8960768 (read in full; supplementary tables not read)
  - kind: url
    value: https://api.crossref.org/works/10.1038/s41598-022-09349-9
    description: Crossref record giving volume 12, article 5285, published 28 March 2022 (read)
---

D. Paez-Granados and A. Billard, "Crash test-based assessment of injury risks for adults and
children when colliding with personal mobility devices and service robots." *Scientific
Reports* 12: 5285, 2022. doi:10.1038/s41598-022-09349-9. Volume and article number are from
Crossref. Open access, CC BY 4.0.

**What was read:** the whole article text. The supplementary tables and the open dataset were
not read.

- **The vehicles** (Results). The robot is Qolo, "a mobility device for individuals with lower
  body disability". Alone it weighs 60 kg, "similar to commercially available delivery and
  cleaning MSRs". With an adult dummy on board it weighs 133 kg, "similar to e-scooters and
  other wheelchairs". MSR is "mobile service robots"; PMD is "personal mobility devices".
- **The dummies** (Results; Methods). A child dummy "akin to a 3–5-year-old child (1.0 m,
  15 kg" and an adult male dummy "(1.8 m, 81.5 kg". "We were, unfortunately, unable to secure a
  female dummy provided with all required sensors for comparison."
- **The tests** (Methods, Experimental procedure). "A total of 14 impacts, over three locations
  (head, chest and lower legs) were recorded with the child dummy." "The adult pedestrian was
  impacted five times on the lower legs." The robot was "driven by the controlled railing system at a constant speed" on
  "a concrete ground", with a flat Nylon impactor of 0.4 m radius.
- **Why those speeds** (Methods). 3.1 m/s "corresponds to a situation in which a pedestrian,
  walking at an average pace of 1.6 m/s (6 km/h or 3.7 mph), would hit a robot moving at a
  speed of 1.5 m/s". "Low velocities correspond to a vehicle travelling at low speed hitting a
  static pedestrian" (Results).
- **Where it strikes** (Methods). A bumper or hull "was most likely to impact the lower leg
  (tibia/fibula) of adults". "For child pedestrians, our findings showed that several mobile
  robots could reach all body parts."
- **Child head** (Results). At 1.0 and 1.5 m/s, "HIC15 values of 10 and 44, respectively".
  At 3.1 m/s, "an HIC15 of 549 (Fig. 2B) which corresponds to a 14% probability of a serious
  injury (AIS3+)". This "exceeds the 5% probability cut-off (HIC15 of 500)".
- **Child chest** (Results). At 3.1 m/s, chest deflections "of 27.6 and 23.4 mm" for the
  133 kg and 60 kg robot, giving "an estimated 50.8% and 32.4% probability of severe injuries
  (AIS3+), resp." "No significant risk of serious injury was found at low (1.0 m/s) and
  moderate speed (1.5 m/s)".
- **Adult lower leg** (Results). Tibia fracture risk "with a probability of 7.7%, 14.9%, and
  33.2% at 1.0, 1.5 and 3.1 m/s, respectively". These are "moderate injury (level 2 on AIS
  scale)".
- **Falls** (Results). A serious head injury on hitting the ground occurred in "7 out of 14
  trials in the child" and "one out of three trials in which the adult fell". Over all trials,
  ground impact "may cause serious head injuries [p(AIS3+)] in 70% and 66% of the cases at low
  and high speeds, respectively". When "the shoulders would hit the ground first" there was no
  head injury; "This happened in 18% of the cases."
- **The fitted model** (Results, Design evaluation). For children under 18 kg, a head impact
  "would result in a concussion even when the vehicle moves as slowly as 0.15 m/s". "The 5%
  cut-off probability of skull fracture in children 3–12 years old is reached at a relative
  speed of 1.41 m/s". "Above 20 kg, the robot’s mass has little bearing on impact". "Risks
  reduce importantly for robot’s masses less than 10 kg."
- **Hull material** (Results). Against Nylon at 3 GPa, carbon fibre at 10 GPa gave "a 15%
  increased injury level", HDPE "reduced injuries by 29%", and EPDM rubber "reduced the injury
  risk by up to 82% for peak accelerations and 93% in the HIC index".
- **Their conclusion** (Discussion). "Impact modelling analysis suggested that speed limit
  around vulnerable populations was the most efficient approach for mitigation (see, Fig. 6A),
  followed by hull material choice".

## Defects

- **One test per condition.** Each speed and body part was hit about once. [verified] The
  percentages are injury-curve probabilities read off one measurement, not shares of many
  crashes. [inference]
- **Dummies, not people.** "neither the dummy nor simulated tests capture the dynamics and
  variability of pedestrians’ responses", so whether an impact causes a fall "remains
  difficult" to estimate. [verified]
- **Child curves are scaled from adults.** "only hard thresholds or IARV are set for child
  injuries, and no agreement on the probability of injury exists". The authors scale adult
  curves as "a conservative measurement". [verified]
- **One robot, one impactor.** A flat Nylon impactor on one research robot stood for all
  delivery and cleaning robots. [verified] Real hull shapes and heights differ. [inference]
- **Material results are simulated.** The model was "validated with a single material in our
  study". [verified]
- **No collision counts.** Nothing here says how often sidewalk robots hit people. [verified]
