---
name: "Tomasi, Nikolopoulou, Giridharan, Löve & Ratti 2023 — Definition of a maximum threshold of direct solar radiation exposure for pedestrians of diverse walking abilities"
description: "A physiological model of how much direct sun a walker can take before the added heat load exhausts them, set for two profiles, a young adult and an older person with impaired mobility, and run on simulated clear-sky summer hours in Milan; no pedestrians were measured; read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: identifier
    value: doi:10.1007/s00484-023-02567-4
    description: "International Journal of Biometeorology 68(1): 17–31, published online 4 November 2023"
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10752918/fullTextXML
    description: Europe PMC full text (PMC10752918), CC BY, as read
---

M. Tomasi, M. Nikolopoulou, R. Giridharan, M. Löve and C. Ratti, "Definition of a maximum
threshold of direct solar radiation exposure for pedestrians of diverse walking abilities."
*International Journal of Biometeorology* 68(1), 17–31. Bibliographic details from Crossref.
The whole text was read, with Appendix A in part; the figures were not read off.

## What the source says

- **Aim.** "This paper proposes a maximum threshold of direct solar radiation exposure for
  pedestrians based on activity, user profile and environmental conditions, defined as the
  difference between the energy consumption before feeling exhausted and the energy cost of
  walking." (Abstract.)
- **Two profiles, not two groups of people.** "Two user profiles are defined, a young adult
  and an elderly person with mobility impairment." (Profiling users.)
- **Walking speeds and costs (Table 1).** Young adults: resting 1.001 met, walking speed
  1.342 m/s, gross cost of walking 2.91 met. Elderly: 0.753 met, 0.794 m/s, 3.05 met. The
  young adult speed is from "the review by Bosina and Weidmann (2017)". For the elderly
  profile, "Oxley et al. (2004) reported walking speeds of pedestrians with different
  assisting devices and levels of physical ability. The average walking speed was 0.79 m/s".
  "The energy cost of walking for young adults and elderly pedestrians is similar: that is
  because it is calculated for the appropriate walking speed of each group".
- **The budget.** "the adopted values of maximum energy capacity were 10 met for young adults
  and 7 met for the elderly. These values refer to a 35-year-old who does not exercise and a
  70-year-old man, respectively". "A person can continuously perform physical activity as
  long as 50% of their maximum energy capacity is not reached (ASHRAE 2005)." "∆met for
  walking was set to 2.1 and 0.5 met for young adults and the elderly respectively." "if
  young adults and the elderly were at rest, the adaptation thresholds were 4.0 and 2.8 met
  respectively." (Maximum energy capacity threshold.)
- **What "walkable" means.** "the term ‘walkable’ was used to define thermal conditions
  allowing the considered pedestrian to walk under a percentage of DSR exposure without
  feeling exhausted." The heat stress threshold is "UTCI = 26 °C". The model assumes a
  shaded and sunny stretch alternate with no transition: "the two conditions were assumed as
  an instantaneous variation in the heat exchange".
- **Case study.** An open area in Milan, weather file Milano-Linate, 21 June to 22 September,
  clear-sky hours from 9 am to 6 pm local summer time. "In the end, 274 h were analysed".
- **Heat in the shade.** "210 h resulted in heat stress already in shaded conditions, at
  various levels: 135 moderate, 73 strong, and 2 very stronger heat stress".
- **Results, open area (Results).** "For young adult pedestrians, open areas in Milan
  resulted in being always walkable for 121 h. On the other hand, 105 h were too much
  challenging for their metabolic system, also in shaded conditions." "walking outdoors would
  not be recommended for 38% of the analysed hours under clear skies in summer." "For elderly
  pedestrians, the situation was more critical, as expected: walking under the sun would have
  been possible only for 59 h (21%), and additional 32 h would require different percentages
  of shade."
- **One hour worked through.** At 10 am on 6 July, "elderly pedestrians can walk for up to
  71% of the time under the sun without feeling exhausted. Therefore, if a trip of ten
  minutes is hypothesised, this means that they would need at least three minutes in the
  shade; instead, young adults could complete the trip without the need to find shade."
- **A street canyon.** "An urban canyon 15 m wide and of H/W = 1.0 was modelled", morning
  hours 9 to 11 am, "A total of 79 h". "30% of the hours are categorised as always walkable
  for elderly pedestrians." "if 70% of pedestrian paths would be shaded during morning hours,
  walkability for elderly pedestrians would increase by 42%, reaching 43% of walkable morning
  hours from the dataset (34 h)."
- **What it leaves out.** "Being based on physiology, this research does not take into
  consideration the psychological component of thermal comfort, or behavioural adaptation".
  "the UTCI scale was not adapted to metabolic activity and walking speed". (Discussion.)

## Defects noticed

- **No pedestrians measured.** Every result is a model output for two assumed profiles. No
  walker's heat strain, exhaustion or route was observed, so nothing validates "walkable".
- **The ratio is stated as three, but the budgets give about four.** The abstract and the
  conclusions say young adults' budget is "three times higher" than the elderly's. The
  walking budgets as stated are 2.1 and 0.5 met, a ratio of about 4; at rest they are 4.0 and
  2.8, a ratio of about 1.4.
- **The elderly profile mixes sources.** Its capacity is that of "a 70-year-old man", its
  speed is from pedestrians with walking aids, and its walking cost is read off a curve for
  older adults with impaired motor skills.
- **An exhaustion rule borrowed from sustained work.** The 50% of maximum capacity limit is
  an ASHRAE rule for continuous activity, and the model treats absorbed solar heat as
  equivalent to extra metabolic effort. Neither step is tested here.
- **A result at odds with ordinary life.** The model says a young adult should not walk at
  all, even in shade, in 105 of the 274 clear summer daytime hours in Milan. People do walk
  then; the paper does not reconcile this.
- **Short trips assumed, but no trip length used.** The budget is a rate in met, and the
  exposure is a share of time, so a 2-minute and a 40-minute trip get the same answer.
