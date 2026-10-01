---
name: Bando et al. 2000 — Delay of vehicle motion in the Optimal Velocity Model
description: "Analytical and numerical study of the Optimal Velocity Model with no explicit reaction delay: the lag between successive vehicles' velocity changes for a leader–follower pair, a queue starting at a green signal, and congested stop-and-go flow, using an optimal-velocity function fitted to a Chuo Motorway car-following experiment. arXiv preprint read in full."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://arxiv.org/abs/patt-sol/9608002v1
    description: arXiv preprint v1, 6 August 1996, 15 pages, as read
  - kind: url
    value: https://doi.org/10.1007/bf03167348
    description: publisher DOI (not read)
---

Masako Bando, Katsuya Hasebe, Ken Nakanishi and Akihiro Nakayama, "Delay of vehicle motion in
traffic dynamics." *Japan Journal of Industrial and Applied Mathematics* 17, 275–294, 2000.
Authors, title, journal, volume, pages and DOI are from Crossref.

**What was read:** the whole arXiv v1 preprint. It is not the version of record.

## The model (§1)

- **Equation (1).** ẍn(t) = a{V(∆xn(t)) − ẋn(t)}, where ∆xn is the headway and "sensitivity
  a is a constant parameter". "A driver reacts according to the difference between the
  vehicle’s velocity and the optimal velocity V (∆x)".
- **Two delays.** The authors separate "delay time of response", the "physiological and
  mechanical time lag", from "delay time of vehicle motion", "a period from the time of
  velocity change of a vehicle to that of following one". The paper studies the second "in OVM
  with no explicit delay time".
- **Equation (20), the optimal-velocity function.** "V (∆x) = 16.8 [tanh 0.0860 (∆x − 25) +
  0.913] (for ∆x > 7m)", and 0 below 7 m. Its "parameters are determined from the
  car-following experiment on Chuo Motorway": the inflection point is at a headway of 25 m and 55 km/h, "the maximal velocity is Vmax = 115 km/h and the minimal headway is ∆xmin = 7.0 m,
  which includes the length of the vehicle (5 m)".

## Results

- **Leader and follower** (§2). With f the slope of V at the headway b, "f = a/2 is the
  critical point for the instability condition of homogeneous flow". "T tends to 1/f when a is
  close to its critical value 2f".
- **Queue at a signal** (§3). Vehicles start at rest with "∆xn (0) = 7(m)". "If the light
  changes to green, the top vehicle will first accelerates to start". "except first several
  vehicles, every vehicle in the queue almost replicates the behavior of its preceding one with
  a certain delay". "we can estimate the delay time T = 1.10 s for a = 2.0 s−1 and T = 1.03
  s for a = 2.8 s−1". The authors add that "this definition of the delay time slightly differs
  from a time lag with which the successive vehicles start".
- **Highway flow, by headway** (§4, Tables 1–2, simulated T in seconds):

  | ∆x (m) | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 50 |
  |---|---|---|---|---|---|---|---|---|
  | a = 2.0 s−1 | 2.6 | 1.35 | 0.95 | 0.85 | 0.95 | 1.35 | 2.6 | 13 |
  | a = 2.8 s−1 | 2.6 | 1.35 | 0.85 | 0.75 | 0.85 | 1.35 | 2.6 | 13 |

  Flow is unstable at 20–30 m for a = 2.0 and only at 25 m for a = 2.8.
- **Stop-and-go limit cycle** (§4). "For sensitivity a = 2.0 s−1 , we find C(12.51, 2.05) and
  F (37.50, 28.55) yielding the delay of vehicle motion T = 0.943 s and the back velocity of
  the boundary vB = 11.2 m/s. As for a = 2.8 s−1 , C ′ (21.89, 10.92) and F ′ (28.11, 19.68)
  yielding T = 0.711 s and vB = 19.9 m/s."
- **Conclusion** (§5). "the delay time of motion arises as an effect of dynamical equation
  itself without any explicit introduction of τ".

## Defects

- **No data are compared.** The paper says delay times "are usually observed to be of order 1
  second" but cites no measurement and plots none against the model. [verified] Its claim to
  "explain the delay times observed" is therefore a match of order of magnitude only.
  [inference]
- **An unsourced premise.** "it is known that the physiological response time is of order 0.1
  second, not of order 1 second." [verified] No source is given. [verified] Measured driver
  brake reaction times in the corpus run near 1 s and more, so the premise is doubtful.
  [inference]
- **Summary and text disagree.** §5 item 2 gives "T = 1.03 s for a = 2.0 s−1", where §3 has a
  = 2.8. [verified] §5 item 3 gives "T = 0.9471 s" where §4 has 0.943 s. [verified] §5 also
  says "6 second for the case ∆x = 6 m", which matches no table, since V is zero below 7 m.
  [verified] It is probably a typo. [inference]
- **"optical velocity function"** appears twice in §5 for optimal velocity. [verified]
- **One vehicle type, one fit.** Every result uses the single Chuo Motorway function and
  identical vehicles. [verified] The queue's T is a lag between velocity curves, not the
  stop-line headway or a saturation flow, which the paper does not report. [verified]
