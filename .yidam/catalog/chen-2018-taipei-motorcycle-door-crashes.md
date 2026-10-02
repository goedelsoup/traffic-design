---
name: "Chen, Wang, Linkov & Pai 2018 — Motorcycle door crashes: An evaluation of crash characteristics in Taipei City, Taiwan"
description: "8,237 motorcyclist casualties in door crashes with four-door vehicles in Taipei City, 2010–2015, from police crash records linked to the city's emergency medical service records, which say which door opened; a mixed multinomial logit of which door was involved; read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: identifier
    value: doi:10.1371/journal.pone.0208016
    description: PLOS ONE 13(12), e0208016 (2018)
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6307746/fullTextXML
    description: Europe PMC full text (PMC6307746), read in full with Tables 1–3
---

P.-L. Chen, M.-H. Wang, V. Linkov and C.-W. Pai, "Motorcycle door crashes: An evaluation of
crash characteristics in Taipei City, Taiwan." *PLOS ONE* 13(12): e0208016 (2018).
Bibliographic details from Crossref.

## What was read

The whole article, with Tables 1–3.

- **Setting.** "In Taiwan, traffic travels to the right side." (Introduction.) So the driver's
  door and the left rear door open onto the traffic side. The authors define the crash as one
  "in which an inattentive car driver infringes upon the ROW of an approaching motorcyclist by
  opening the car door". (Introduction.)
- **Why linked data.** "Detailed information on which door was opened in motorcycle door
  crashes is not available in the National Traffic Crash Dataset." The Taipei emergency
  medical service records give "left front driver door, left back passenger door, right front
  passenger door, and right back passenger door". (Method, Data sources.)
- **Counts.** "Data on a total of 8237 motorcyclist casualties were extracted from the records
  on motorcycle door crashes with four-door vehicles in Taipei City, of which 6993 cases
  (84.9%) involved the driver door, 1038 cases (12.6%) involved the left back passenger door,
  and 206 cases (2.5%) involved the right passenger door." (Method.) The two right-side doors
  "were combined due to a scarcity of data". (Definition of variables.)
- **Severity.** Fatality was 3.4%, 1.2% and 0.2% for driver-door, left passenger-door and
  right passenger-door crashes. (Table 1.)
- **Illegal parking.** Present in 33.5%, 19.4% and 6.7% of the three groups. (Table 1.)
- **Taxis.** 10.3%, 31.7% and 24.3% of the vehicles in the three groups were taxis. (Table 1.)
  "The current traffic regulations in Taiwan require that all taxi passengers alight from the
  right passenger door (i.e., the kerbside)." (Discussion.)
- **Earlier report.** The Liberty Times reported "an average of five motorcyclists died and
  1260 motorcyclists were injured due to door crashes annually in Taipei City" in 2010–2012.
  (Introduction.)
- **The model.** A mixed multinomial logit of which door was involved, with "The right
  passenger-door crash is the baseline case". (Table 2 note.) Elasticities include illegal
  parking 196% for the driver door and 88% for the left back door; taxi 139% for the left back
  door; elderly car occupant 227% for the driver door. (Table 3.)
- **Dutch Reach.** It requires occupants to "open the car door using the far hand, thereby
  turning their body and thus ensuring that they can view the traffic behind. Since year 2013,
  the Dutch Reach has been regulated in the licensure test in Taiwan." Since 2016 "those not
  obeying the Dutch Reach fail their driving test." (Discussion.)
- **Limits stated.** Not available: "motorcycle speed, geometric factors, and other rider and
  car occupant attributes". (Discussion.)

## Defects noticed

- **The outcome is which door, not whether a crash happens.** Every case is a door crash, and
  the model compares door types against the right-side doors. So "illegal car parking
  increased the probability of driver-door and left passenger-door crashes" means that more
  of the door crashes with illegal parking involved a traffic-side door. It does not mean
  that illegal parking made door crashes more likely. The abstract
  and discussion read the results as causes of crashes.
- **Elasticities that cannot hold as stated.** The driver's door is already 84.9% of cases. An
  average increase of 196% or 227% in its probability would take it above 1, so Table 3
  cannot be read as a change in share.
- **The likelihood-ratio statistic does not follow.** The text gives log-likelihoods of
  "11327.2" (the multinomial logit, the sign dropped) and −10,973 (the mixed logit). Twice
  their difference is about 708, not the 312.6 reported.
- **Speed: available or not.** Speeding is a variable, "when a police report indicated that
  the motorcycle exceeded the posted speed limit", yet the limitations say motorcycle speed is
  not available.
- **An interaction not in the table.** The discussion reports a "teenage motorcyclists and
  speeding" interaction; Table 2 has only an unhelmeted-and-speeding interaction.
- **Whose age and sex.** "Car occupant" is not defined as the person who opened the door. A
  car occupant under 18 appears in 17.7% of driver-door crashes, which is hard to square with
  the legal driving age of 18 that the paper cites, unless the occupant is not the driver.
- **Fatality base not stated.** Table 1's fatality percentages are not defined (per casualty
  or per crash).
- **Exposure.** Nothing on parked cars, door openings or motorcycle traffic, so no rates.
- **Data not open.** Only researchers in Taiwan may apply for the records.
