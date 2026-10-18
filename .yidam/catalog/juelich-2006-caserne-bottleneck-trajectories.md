---
name: "Jülich Pedestrian Dynamics Data Archive — Bottleneck, Caserne (2006): trajectories and run metadata for unidirectional flow through a 4 m bottleneck 0.9–2.5 m wide"
description: "The archive's trajectory files and run metadata for the experiment Liao et al. 2016 call EG, read by the ped-dynamics-archive connector; crossing times kept as a compact fixture and specific flow recomputed per run at the bottleneck's middle."
type: dataset
obtained: true
retrieved: 2026-10-18
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.34735/ped.2006.2
    description: archive DOI for the experiment
  - kind: url
    value: https://ped.fz-juelich.de/da/doku.php?id=bottleneck2
    description: archive page, with the data table
  - kind: url
    value: http://ped.fz-juelich.de/experiments/2006.11.27_Duesseldorf_Casern/data/eg/2006bottleneck2_trajectories_txt.zip
    description: "trajectories, 11,485,217 bytes (sha256 a66ed94a…), read at fetch and reduced to crossing times"
  - kind: url
    value: http://ped.fz-juelich.de/experiments/2006.11.27_Duesseldorf_Casern/data/eg/2006bottleneck2_metadata.json
    description: "run metadata, 25,537 bytes (sha256 517a9813…), read at fetch"
---

Forschungszentrum Jülich, Institute for Advanced Simulation 7, *Pedestrian Dynamics Data
Archive*: "Bottleneck, Caserne", collected 27 November 2006 in Düsseldorf. The archive asks
users to name the DFG grants KL 1873/1-1 and SE 1789/1-1.

## What was read

- **Trajectories.** One file per run, with person id, frame at 25 frames per second, and x, y
  and z in centimetres. Walkers move toward +y. The bottleneck runs from y = 0 to 4 m, at
  x = ±b/2.
- **Metadata.** Ten runs vary the width: 0.9, 1.0, 1.1, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2 and
  2.5 m, with 170–179 tracked walkers each. Three more, l0, l2 and l4, vary the bottleneck's
  length at 1.2 m. All are marked published.
- **Kept.** At fetch, each walker's first crossing of the lines y = 0.5, 2.0 and 3.5 m,
  within the opening's lateral bounds plus 0.2 m, is kept in
  `fixtures/ped-dynamics-archive/eg2006/crossings.json`. The zip is not kept; see the
  [later-experiments decision](../decisions/ped-dynamics-archive-later-experiments.yml).
- Computed by the [ped-dynamics-archive connector](../computed/ped-dynamics-archive.yml).

## Specific flow at the bottleneck's middle, y = 2.0 m

J = N / Δt from the first walker's crossing to the last, divided by the width, in persons
per metre per second. "Middle 80%" is (n − 1) / Δt over the middle 80% of crossings.

| Width | N | N / b | J / b | Middle 80% | Lines 0.5–3.5 m |
|---|---:|---:|---:|---:|---|
| 0.9 m | 170 | 189 | 1.729 | 1.731 | 1.710–1.758 |
| 1.0 m | 178 | 178 | 1.803 | 1.830 | 1.792–1.824 |
| 1.1 m | 179 | 163 | 1.787 | 1.789 | 1.769–1.804 |
| 1.2 m | 178 | 148 | 1.895 | 1.870 | 1.863–1.914 |
| 1.4 m | 176 | 126 | 1.902 | 1.920 | 1.882–1.924 |
| 1.6 m | 178 | 111 | 1.694 | 1.740 | 1.662–1.748 |
| 1.8 m | 176 | 98 | 1.903 | 1.913 | 1.865–1.955 |
| 2.0 m | 178 | 89 | 1.703 | 1.712 | 1.635–1.754 |
| 2.2 m | 177 | 80 | 1.738 | 1.833 | 1.680–1.810 |
| 2.5 m | 176 | 70 | 1.937 | 1.980 | 1.891–2.006 |

Every walker tracked crosses the middle line. Least squares through the origin on the ten
flows gives 1.818 per metre per second.

## Defects noticed

- **The length runs are left out.** l0, l2 and l4 vary the length, not the width. At l0 only
  146 of 178 walkers cross y = 2.0 within the bounds, probably because with no long bottleneck
  they have spread sideways by then.
- **Liao et al. measure differently.** They take Voronoi flow over the steady state at the
  bottleneck's entrance, so their EG slope is not this table's.
