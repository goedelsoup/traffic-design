---
name: "Troutbeck and Brilon 1997 — Unsignalized Intersection Theory"
description: "Chapter 8 of the FHWA Traffic Flow Theory monograph: gap-acceptance capacity of a minor stream giving way to a priority stream, Adams' delay, the M/G/1 and M/M/1 queue delays below capacity, and the time-dependent delay over a finite period. Sections 8.4.1–8.4.6 read from the FHWA PDF."
type: report
obtained: true
retrieved: 2026-10-25
location:
  - kind: url
    value: https://www.fhwa.dot.gov/publications/research/operations/tft/chap8.pdf
    description: "FHWA publications, Traffic Flow Theory, chapter 8, 49-page PDF as read (sha256 84b007cc…); the PDF's metadata gives title Traffic Flow Theory, author FHWA, created 3 December 1997"
---

R. J. Troutbeck and W. Brilon, "Unsignalized Intersection Theory." Chapter 8 of *Traffic
Flow Theory*, Federal Highway Administration. Authors and chapter title are from the PDF's
first page; the year is the PDF's creation date. The monograph's editors and front matter
were not read.

## What was read

- **Scope** (§8.1, p. 8-1). "Unsignalized intersections give no positive indication or
  control to the driver. He or she is not told when to leave the intersection." The chapter
  notes "similarities between the material in this chapter and Chapter 9 dealing with
  signalized intersections". Chapter 9 was not read.
- **Capacity** (§8.4.1, p. 8-15). With random priority arrivals and constant critical gap
  t_c and follow-up time t_f, the minor stream's capacity is
  q_m = q_p·e^(−q_p·t_c)/(1 − e^(−q_p·t_f)) (Eq. 8.32), q_p the priority flow (veh/s).
  These "idealized assumptions … are not realistic". Spreads in t_c and t_f lower capacity.
  Inconsistent drivers and more realistic priority headway distributions raise it. Grossmann found by simulation
  that "these effects compensate each other so that the simple capacity equations, 8.32 and
  8.33, also give quite realistic results in practice."
- **Adams' delay** (§8.4.2, p. 8-18). The average delay is D = D_min(1 + (γ + εx)/(1 − x))
  (Eq. 8.42), with x = q_n/q_m the degree of saturation. "D_min has been termed Adams' delay
  after Adams (1936). Adams' delay is the average delay to minor stream vehicles when minor
  stream flow is very low. It is also the minimum average delay experienced by minor stream
  vehicles." For random minor arrivals γ = 0, and ε "is approximately equal to 1.0". For
  Tanner's Borel–Tanner priority stream with minimum headway t_m,
  D_min = e^(q_p(t_c − t_m))/((1 − t_m·q_p)·q_p) − t_c − 1/q_p + q_p·t_m²(2t_m·q_p − 1)/(2(1 − t_m·q_p)²)
  (Eq. 8.45).
- **M/G/1 and M/M/1** (pp. 8-18 to 8-19). The minor stream is treated as a queue whose
  server is the first position at the line. With the service time included,
  D = (1/q_m)(1 + C·x/(1 − x)) (Eq. 8.48), C = (1 + C_w²)/2, C_w the coefficient of
  variation of service times. C = 0.5 is the M/D/1 queue and C = 1 the M/M/1. "Neither of
  these simple solutions applies exactly to the unsignalized intersection problem. However,
  as an approximation, some authors recommend the application of Equation 8.48 with C = 1."
  The M/G/1 formula with p_0 = 1 − x "is of sufficient reality for practical use at
  unsignalized intersections."
- **Steady state** (§8.4.5, p. 8-25). The queueing solutions are steady-state ones,
  "only applicable when the degree of saturation x is less than 1". They are useful
  approximations if the period T is "considerably greater than" 1/(√q_m − √q_n)²
  (Eq. 8.63), and only "if q_m and q are nearly constant during time interval T".
- **Peak period** (p. 8-26). Kimber and Hollis's peak-period delay (Eq. 8.64) uses a factor C
  "= 1 for unsignalized intersections and C = 0.5 for signalized intersections (Kimber and
  Hollis 1979)."
- **Time-dependent delay** (p. 8-28). Setting ε = 1, γ = 0 and D_min = 1/q_m in Akçelik and
  Troutbeck's non-steady-state delay (Eq. 8.74) gives the M/M/1 form
  D = 1/q_m + (T/4)[(x − 1) + √((x − 1)² + 8x/(q_m·T))] (Eq. 8.75), with no initial queue.
  Flows are in veh/s and T and D in seconds.
- **Not read.** §8.4.3–8.4.4 (queue lengths and stops) beyond their equation numbers, §8.5
  onward, and the references, so Adams' 1936 paper and Tanner's 1962 one are known here only
  as this chapter states them.
