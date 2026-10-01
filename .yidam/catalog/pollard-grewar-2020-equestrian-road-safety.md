---
name: "Pollard & Grewar 2020 — Equestrian road incidents reported to the British Horse Society, 2010–2020"
description: "4,107 self-reported road incidents involving horses in the UK. Drivers passing too close featured in 84.2% and a collision in 20.9%; collisions were most often to the horse's rear. Multivariable models compare collisions with near-misses and horse deaths with other incidents. Read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7765430/fullTextXML
    description: Europe PMC full text (PMC7765430), CC BY 4.0, as read
  - kind: url
    value: https://doi.org/10.3390/ani10122403
    description: publisher DOI
---

D. Pollard and J. D. Grewar, "Equestrian Road Safety in the United Kingdom: Factors Associated
with Collisions and Horse Fatalities." *Animals* 10(12) (2020) 2403, published 15 December
2020. Authors, title, journal, volume, issue, article number and date are from Crossref.

**What was read:**
- **Data** (§2): incidents reported on the British Horse Society's online form, January 2010
  to September 2020, by riders, handlers, drivers or witnesses. Speeding is "as perceived by
  the reporter". A collision is "any unintended physical contact" between horse, rider,
  handler or horse-drawn vehicle and a vehicle. The Society's "Dead? or Dead Slow?" campaign,
  launched in 2016, advises passing "wide (2 m distance) and slow (maximum of 15 mph or
  24 km/h)".
- **Incidents** (§3, Table 1): 4,107 after exclusions. 89.9% involved ridden horses; 74.4%
  were in rural areas; 32.4% on 60 mph roads. Passing too close 84.2%, road rage 40.3%,
  speeding 40.1%, both close and speeding 34.8%. Collision 855 of 4,094 (20.9%); of 771
  collisions with a struck area given, 486 (63.0%) struck the horse's rear. Horse killed 130
  (3.2%); rider or handler killed 21 (0.5%). High-visibility clothing worn in 3,608 of 3,958
  (91.2%). Riders: median age 40, 88.8% female, 72.9% with more than 15 years on the road.
- **Collision model** (§3.5, Table 2): mixed-effects logistic regression, collisions against
  other incidents. Against "speeding only": passing too close only OR 18.3 (6.5–51.6);
  speeding and passing too close OR 4.4 (1.7–11.7); neither OR 6.9 (2.4–20.0). Speed limits of
  20, 30 and 40 mph OR 3.2, 1.9 and 2.0 against 60 mph. Road rage OR 0.2 (0.2–0.4).
  High-visibility clothing OR 0.2 (0.1–0.4). Rider age OR 0.97 per year. 2010–2015 OR 3.6
  against 2016–2020.
- **Horse-fatality model** (§3.6, Table 3): perceived speeding OR 2.3 (1.2–4.6); collision
  OR 73.2; horse fell OR 5.2; loose horse OR 75.0 (19.8–284.0) against ridden or driven.
- **Limitations** (§4.3): self-reported; "a likely bias in reporting, with more serious
  incidents also more likely to be reported"; speed, distance and injury are subjective.

**Defects noticed:**
- Every comparison is within reported incidents. The odds ratios contrast collisions with
  near-misses, not exposed riders with unexposed ones. The abstract's "Wearing high
  visibility clothing reduced odds of collision" states a cause that this design cannot show.
- The reference category "speeding only" is itself a collision-poor group: incidents with
  neither speeding nor close passing also had 6.9 times its odds. The 18.3 is therefore
  partly a property of the reference.
- The abstract's "A fatal injury to a horse was almost 12 times as likely to result in severe
  to fatal rider/handler injury" reverses Table 3, where rider injury is a predictor of horse
  death (OR 11.8).
- Table 2 gives the North East a coefficient of 0.7 with OR 1.1, though exp(0.7) is about
  2.0. Table 1 gives riders aged 16–25 as 692 (8.0%), with a CI of 16.8–19.2; 692 of 3,846 is
  18.0%.
- §3.5 reports a Hosmer–Lemeshow test for "the ordinary logistic regression model" under the
  mixed-effects collision model.
