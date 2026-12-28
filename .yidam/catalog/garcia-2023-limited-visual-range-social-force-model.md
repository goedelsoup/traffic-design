---
name: García et al. 2023 — Limited visual range in the social force model
description: "Simulated flow through 0.8–2.4 m gates and speed–density curves under three later social force specifications, compared with experiments; symmetric forces overestimate how flow grows with width and an asymmetric one fits; accepted manuscript read."
type: paper
obtained: true
retrieved: 2026-12-28
location:
  - kind: identifier
    value: doi:10.1016/j.physa.2023.128461
    description: "published version, Physica A 612, 128461 (not read)"
  - kind: url
    value: https://bird.bcamath.org/bitstream/20.500.11824/1538/1/Manuscript.pdf
    description: authors' manuscript in the BCAM repository, as read
---

A. García, D. Hernández-Delfín, D.-J. Lee and M. Ellero, "Limited visual range in the Social
Force Model: Effects on macroscopic and microscopic dynamics." *Physica A* 612, 128461 (2023).

**What was read:** the manuscript's abstract, §§2–4.1 and conclusion. The rest was searched, not
read through.

- **What is simulated (§2).** Three versions with body and friction contact forces, which the
  1995 model lacks: a circular repulsion, an elliptical one stretched by the *relative*
  velocity over ΔT, and the elliptical one weighted down for people behind (λ = 0.1). None is
  the 1995 specification, where only the other walker's speed stretches the ellipse.
- **Set-up (§3).** 300 disks 0.5 m across, desired speed 1.45 ± 0.23 m/s, in a 5 m corridor
  with a gate 0.8 to 2.4 m wide. Flow is a regression of people out against time, without the
  first and last 15. In these runs ΔT = 1 s, τ = 1 s and B = 0.6 m.
- **Flow against width (§4.1.1).** The symmetric versions "can correctly reproduce the data for
  the smallest exit widths b = 0.8 and 1.2 m, but numerical results deviate for the widest gates,
  significantly overestimating the slope of the flow-gate relation." The asymmetric one is
  "much closer" at 1.6 to 2.4 m.
- **Fit (§6).** With A = 60 N and diameters of 0.40 or 0.45 m the asymmetric version reproduces
  both the bottleneck flows and the speed–density relation.
- The authors say the model's ability to reproduce such results "has scarcely been studied".

## Defects

- The flows are in figures only, and no value was read off them here.
- The best set was chosen to fit the same data it is then said to reproduce.
