---
name: "Liao, Seyfried, Zhang, Chraibi, Zhu & Zhang 2016 — Measuring the steady state of pedestrian flow in bottleneck experiments"
description: "Three Jülich bottleneck series (EG 2006, AO and UO 2009), 0.7–5.0 m wide, analysed for when the flow reaches a steady state; restates that flow grows linearly with width at about 1.9 per metre per second and finds the slope differs between experiments; read in full from arXiv."
type: paper
obtained: true
retrieved: 2026-10-18
location:
  - kind: identifier
    value: doi:10.1016/j.physa.2016.05.051
    description: published version, Physica A 461:248–261 (2016); not fetched
  - kind: url
    value: https://arxiv.org/abs/1506.02433
    description: arXiv preprint, "Steady State of Pedestrian Flow in Bottleneck Experiments", read in full
---

W. Liao, A. Seyfried, J. Zhang, M. Chraibi, K. Zhu and N. Zhang, "Measuring the steady state
of pedestrian flow in bottleneck experiments." *Physica A* 461: 248–261, 2016. arXiv 1506.02433.

## What was read

The whole arXiv version.

- **The width rule, as the literature stands** (§1): flow "was shown afterwards by more
  detailed experiments to be linearly dependent on bottleneck width. The slope of the linear
  function is approximately 1.9 (m·s)−1 with bottleneck width ranging from 0.7 m to 5.0 m".
  The sources it cites are Seyfried et al. 2009, Rupprecht et al. 2011 and Liao et al. 2014.
  Below 0.7 m "the slope of the linear function decreases with increasing bottleneck width".
- **Other factors, as reported** (§1): Nagai et al. found "flow increases with increasing
  initial density but the rate of the increase decreases". "Wider width of the passage in
  front of bottleneck leads to higher flow", and the flow "also increases with increasing
  distance between bottleneck and holding area".
- **Table 2, the three series.**

  | Series | b (m) | l (m) | N | ρini (m⁻²) |
  |---|---|---|---|---|
  | EG | 0.9, 1.0, 1.1, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.5 | 4.0 | 180 | 2.6 |
  | AO | 2.4, 3.0, 3.6, 4.4, 5.0 | 1.0 | 350 | 3.0 |
  | UO | 0.7–2.0, in three set-ups | 0.1 | 150, 250, 400 | 3.0 |

  EG was run in Düsseldorf in 2006, and AO and UO there in 2009. The AO holding area was
  "semi-circular with radius 8.6 m".
- **Method.** Flow is J = ρ·v·W from Voronoi density and speed. "The measurement line of
  pedestrian flow is always at the beginning of the bottleneck."
- **Result** (§3.2): "the flow is linearly dependent on bottleneck width but the slope of the
  linear function varies in different experiments. This reconfirms the result that the flow
  per unit width is constant as bottleneck width changes". The per-run flows are given only
  in a figure.
- **Steady state.** The gap between a run's flow over all states and its steady-state flow
  depends mainly on N/b, the participants per metre of width. Its critical value "is
  approximately 115 persons/m". Above it, "the steady state is quickly reached and the duration
  of steady state is long". The authors leave "the composition of participants and the
  motivation of the experiments" outside the work.

## Defects noticed

- **No specific flow is printed per run.** The slopes for EG, AO and UO are read off a
  figure, not stated. The archive's EG and AO trajectories are recomputed by the
  [ped-dynamics-archive connector](../computed/ped-dynamics-archive.yml) instead.
- **Several runs fall below the paper's own steady-state criterion.** By Table 2's N/b
  column, AO at 3.6 m and wider and EG at 1.6 m and wider are under 115 persons/m.
- **The text contradicts Table 2.** §3.2 says l, w, d, N and ρini "are same in the experiments
  EG and AO", but Table 2 gives them as different. EG has l 4.0 m, w 7.0 m, d 4.0 m, N 180 and
  ρini 2.6, while AO has 1.0 m, 18.0 m, 0, 350 and 3.0. Why the slope differs between
  experiments is not analysed.
