---
name: "Kesting, Treiber & Helbing 2007 — MOBIL: general lane-changing model for car-following models"
description: "Defines lane-change incentive and safety criteria in terms of the accelerations a car-following model computes for the changing vehicle and its old and new followers, weighted by a politeness factor; simulated with the IDM on a two-lane road with an on-ramp. No empirical calibration. Read in full from the authors' preprint."
type: paper
obtained: true
retrieved: 2026-10-21
location:
  - kind: url
    value: https://mtreiber.de/publications/MOBIL_TRB.pdf
    description: author-hosted preprint, revision dated 15 November 2006, as read (17 pages)
  - kind: url
    value: https://doi.org/10.3141/1999-10
    description: publisher DOI of the published version, not read
---

A. Kesting, M. Treiber and D. Helbing, "General Lane-Changing Model MOBIL for Car-Following
Models." *Transportation Research Record: Journal of the Transportation Research Board* 1999
(2007) 86–94. Authors, title, journal, volume and pages are from Crossref. The text read is
the authors' preprint, "Revision date: November 15, 2006" (title page); page numbers below
are the preprint's.

## What was read

The whole preprint, pp. 1–17.

- **Scope.** The model "describes the rational decision to change lanes and, therefore, only
  deals with the operational decision process" (p. 3). "MOBIL is meant to represent only the
  last 'operational' decision whether to immediately perform a lane change or not" (p. 16).
- **Safety criterion.** After the change, the new follower's acceleration must satisfy
  ã_n ≥ −b_safe (Eq. 2, p. 5). b_safe "should be well below the maximum possible
  deceleration b_max, which is about 9 m/s² on dry road surfaces" (p. 6).
- **Incentive criterion, symmetric rules.** ã_c − a_c + p(ã_n − a_n + ã_o − a_o) > Δa_th
  (Eq. 3, p. 6), where c is the changing vehicle and n and o its new and old followers.
  "The value of p can be interpreted as the degree of altruism" (p. 7). With p = 1 and
  Δa_th = 0, a change happens only if it raises the summed accelerations of the three
  vehicles — "'Minimizing Overall Braking Induced by Lane Changes' (MOBIL)" (pp. 4, 7).
- **Asymmetric ('European') rules.** A keep-right bias Δa_bias is added, passing on the
  right is barred unless speeds are below v_crit, "e.g., v_crit = 60 km/h" (pp. 7–8, Eqs.
  5–7).
- **Parameters (Table 1, p. 10).** Politeness factor p "0 ...1"; changing threshold
  Δa_th 0.1 m/s²; maximum safe deceleration b_safe 4 m/s²; bias Δa_bias 0.3 m/s².
- **Simulation (pp. 9–13).** IDM with T = 1.2 s, a = 1.5 m/s², b = 2 m/s², s0 = 2 m; cars
  v0 = 120 km/h and trucks 80 km/h, each ±20%; 20% trucks. Two-lane road 10 km long, inflow
  1000 vehicles/h/lane, on-ramp at 7.5 km with 500 vehicles/h and a 300 m merging length.
  "If a lane change is favorable and safe, the lane change is performed immediately and the
  transition from the present lane to the target lane is neglected" (p. 9).
- **Results.** Within about 500 m of the on-ramp, changes to the left lane rose "by
  approximately a factor of 4" (p. 10). The peak lane-changing rate lies at 10–15
  vehicles/km/lane; "For p = 0, the maximum lane-changing rate is about 1100/h/km (1400/h/km)
  for symmetric (asymmetric) rules. For p = 1, the maximum lane-changing rate is only 600
  (450) vehicles/h/km approximately" (pp. 12–13). At high density "There are still about
  100–200 lane changes per hour and kilometer. This agrees with the findings in Sparmann
  (1978)" (p. 13). Under symmetric rules, p = 1 "increases the mean speed of both lanes for
  traffic densities of about ρ ≤ 20 /km/lane" (p. 14). Raising Δa_th from 0.1 to 0.3 m/s²
  cut the peak by about 100/h/km; b_safe had negligible influence (p. 13).
- **Re-read on 2026-10-21 for the run and its measure (pp. 9–14, Figure 3).** The same
  preprint, sha256 ce10163b….
  - *Vehicles* (p. 9). Desired speeds are "uniformly distributed … with a variation of ±20%
    for each single vehicle". The vehicle length is "4 m for cars and 12 m for trucks". δ and
    s1 are not in the list of IDM parameters. (Corrected on 2026-10-25: Eq. 8 writes δ as 4,
    and Eq. 9 has no s1 term; see below.)
  - *Update* (p. 9). Explicit, ∆t = 0.25 s. 0.25, 0.1 and 0.01 s gave "only a marginal
    quantitative difference" in lane-changing rates. MOBIL's accelerations for the followers
    are evaluated "with the model parameters of the respective successors".
  - *Merge* (p. 9). The ramp is a lane ending in "a 'virtual vehicle' standing at the end of
    the merging lane". The merging vehicle has p = 0.
  - *Two runs.* The spatial run of Figure 2 has a constant inflow of 1000 vehicles/h/lane
    (p. 9). The rate–density curves of Figure 3 come from "multiple simulations … with
    inflows varying from 100 vehicles/h/lane up to 1800 vehicles/h/lane and a constant ramp
    flow of Qrmp = 500 vehicles/h" (p. 12).
  - *The measure* (pp. 10–12). "The road is divided into subsections, e.g., of length
    ∆x = 1 km, and time is divided into time intervals of durations ∆t = 1 min." In each cell,
    "the number n of lane changes and the average density ρ is determined", and
    r(ρ) = n/(∆x∆t) (Eq. 10). Then "we average over all lane-changing rates belonging to the
    same density interval". The interval's width is not stated for the rate. "Taking
    different values of ∆x, ∆t, or ∆ρ have not changed the results qualitatively." The rate
    axis is "1/(h km)" and the density axis "vehicles/km/lane".
  - *Sections* (Figure 3 caption). The curves are "measured in the road sections [5, 6] km
    and [7, 8] km". The text calls the first homogeneous and the second the one "including the
    merging area" (p. 13).
  - *Where the stated figures lie* (p. 13). The maximum "is located between 10/km/lane (for
    p = 1 and asymmetric rules), and 15/km/lane (other cases)". Rates "on the homogeneous road
    section around x = 5.5 km are negligible" near 30 vehicles/km/lane. "For high traffic
    densities, the lane-changing rate does not drop to zero. There are still about 100–200
    lane changes per hour and kilometer."
  - *Figure 3, symmetric rules, read from the plot.* At p = 0 the [5, 6] km curve peaks
    near 1,080 per hour and km, at about 13–15 vehicles/km/lane, and the [7, 8] km curve near
    1,330, at about 12. At p = 1 they peak near 630, at about 15, and near 840, at about 11–13.
    The markers lie about 2 vehicles/km/lane apart. At 30 vehicles/km/lane and above, the
    [5, 6] km curve falls to about 0 and the [7, 8] km curve stays at about 170–440.
  - *Speeds* (p. 13). The mean speeds of Figure 4 come from a virtual detector at x = 5 km,
    in 1-min samples, with density from Q = ρV and classes 2 /km/lane wide.
- **Re-read on 2026-10-25 for the run's IDM and for changes back (pp. 5–9, the references).**
  The same preprint, sha256 ce10163b…, with Eqs. 8 and 9 checked on the rendered page.
  - *δ* (p. 8, Eq. 8). The IDM is written v̇ = a[1 − (v/v0)⁴ − (s*/s)²], and the text names
    the free-road term "a[1 − (v/v0)⁴]". So the run's δ is 4, written into the equation
    rather than listed with T, a, b and s0.
  - *s1 and the desired gap* (p. 8, Eq. 9). s*(v, ∆v) = s0 + vT + v∆v/(2√(ab)). There is no
    s1 term, and nothing floors the sum or its dynamic part. The text says only that the last
    term "is only active in non-stationary traffic" and that "the IDM guarantees crash-free
    driving" (pp. 8–9).
  - *Changing back* (pp. 6, 9). "The incentive criterion is evaluated in each numerical update
    step in the simulation, i.e., the drivers continuously check their incentives. If a lane
    change is favorable and safe, the lane change is performed immediately" (p. 9). Δa_th
    "models a certain inertia and prevents lane changes if the overall advantage is only
    marginal" (p. 6). No least time between one vehicle's changes, and no delay before a
    change takes effect, is stated anywhere in the preprint.
  - *Code* (p. 8 and references). The only software named is Treiber 2006, a reference
    entry that gives the website traffic-simulation.de (scheme dropped here) as one that
    "provides an interactive simulation of the Intelligent Driver Model (IDM) in combination
    with the lane-changing model MOBIL". It is cited for the IDM's
    "descriptive parameters". The preprint does not say that the runs of Figures 2–4 used it,
    and it describes no code of its own. That website was not read. (Its source at commit
    d8966b40 was read on 2026-11-10 and has its own entry,
    [traffic-simulation.de source](treiber-2026-traffic-simulation-de-source.md).)
- **Validation.** "research into empirical justification and model calibration and
  validation is the next step using highly resolved trajectory data" (p. 15).

## Defects noticed

- This is the preprint, not the published version; differences between the two are not
  known.
- Several equation cross-references print as "(??)" (pp. 6, 7, 8).
- "1 km/lane < ρ < 10/km/lane" (p. 12) has a unit slip; 1/km/lane is meant.
- The lane-change rates are simulation outputs of one parameter set on one road layout; no
  observed rate is compared except the one-line agreement with Sparmann (1978), which was
  not read.
- **The stated maxima do not name their section.** The text's "about 1100" and "600" sit
  under a list headed by both sections. Figure 3 places them on the homogeneous [5, 6] km
  curve, whose peaks are near 1,080 and 630. The on-ramp section peaks near 1,330 and 840.
  The "100–200" at high density fits only the on-ramp section. (Reader's inference, from the
  figure.)
- **The density cell is not fully defined.** Whether ρ is per lane over the 1 km cell, and
  whether a ramp vehicle's merge counts as a lane change, is not said. The axis label gives
  per lane.
- The change is instantaneous, so the model says nothing about lane-change duration or the
  lateral movement. (Reader's inference, from p. 9.)
