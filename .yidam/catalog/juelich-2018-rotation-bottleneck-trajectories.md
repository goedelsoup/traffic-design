---
name: "Jülich Pedestrian Dynamics Data Archive — Rotation of the upper body in bottlenecks (2018): trajectories and run metadata for a door 0.4–1.0 m wide at two levels of motivation"
description: "The archive's trajectory files and run metadata for 32 runs through a door-like bottleneck, each width and crowd size run twice with high and twice with low motivation, read by the ped-dynamics-archive connector; crossing times kept as a compact fixture and specific flow recomputed per run."
type: dataset
obtained: true
retrieved: 2026-10-18
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.34735/ped.2018.4
    description: archive DOI for the experiment
  - kind: url
    value: https://ped.fz-juelich.de/da/doku.php?id=rotation_upper_body
    description: archive page, with the set-up and file description
  - kind: url
    value: http://ped.fz-juelich.de/data/experiments/2018.12.17_Juelich_Rotunde_Rotation/data/trajectories_txt.zip
    description: "trajectories, 3,761,610 bytes (sha256 2279c252…), read at fetch and reduced to crossing times"
  - kind: url
    value: http://ped.fz-juelich.de/data/experiments/2018.12.17_Juelich_Rotunde_Rotation/data/2018rotation_metadata.json
    description: "run metadata, 28,036 bytes (sha256 18dbee5e…), read at fetch"
---

J. Schumann, M. Boltes, J. Adrian, A. Graf and colleagues, Forschungszentrum Jülich,
*Pedestrian Dynamics Data Archive*: "Studies on rotation of the upper body in bottlenecks
using a hybrid tracking system", Jülich Rotunde, 17 December 2018.

## What was read

- **Set-up, from the archive page.** "The first 16 studies involved N=25 participants moving
  through a bottleneck with decreasing width of 1.0m, 0.9m, 0.8m and 0.7m. Afterwards, N=8
  participants moved through the bottleneck with a width of 0.7m, 0.6m, 0.5m and 0.4m."
  Participants imagined entering a concert. "To trigger a low motivation the participants were
  told that they own tickets with a seat reservation. To create a higher motivation they were
  told that they own tickets without a fixed seat reservations." "Each run for a combination
  of bottleneck width, N and motivation was conducted twice." They gathered in front of the
  bottleneck before moving through it.
- **Trajectories.** Fused camera tracks, one file per run, with person id, frame at 25 frames
  per second, and x, y and z in metres. Walkers move toward −x through a door 0.13 m deep,
  from x = 0 to −0.13 m, centred on y = 0.
- **Metadata.** 32 runs, all published, each with bottleneck width and motivation. Run names
  follow width, N, h- (low) or h0 (high), and repeat.
- **Kept.** At fetch, each walker's first crossing of x = 0, −0.065 and −0.13 m, within the
  door plus 0.2 m, is kept in `fixtures/ped-dynamics-archive/rotation2018/crossings.json`.
- Computed by the [ped-dynamics-archive connector](../computed/ped-dynamics-archive.yml).

## Specific flow in the door, x = −0.065 m, N = 25

J = N / Δt divided by the width, in persons per metre per second, for the two repeats.

| Width | Low motivation | High motivation |
|---|---|---|
| 1.0 m | 1.651, 1.638 | 2.969, 2.989 |
| 0.9 m | 1.626, 1.680 | 2.584, 2.930 |
| 0.8 m | 1.679, 1.695 | 2.866, 2.775 |
| 0.7 m | 1.754, 1.676 | 3.254, 3.125 |

All 25 walkers cross in every run. Across the three lines no run moves by more than 0.032. Low
motivation spans 1.626–1.754 and high 2.584–3.254. The ratio of high to low, on the means of
the repeats at each width, is 1.668–1.86.

At N = 8 (0.4–0.7 m), low motivation gives 1.59–2.36 and high 2.30–3.15.

## Defects noticed

- **The page calls the door's depth its width.** "To create the impression of walking through
  a door the bottleneck had a width of 0.13m". The trajectories show a door 0.13 m deep.
- **Short runs.** With 25 walkers a run lasts 8–21 s between the first and last crossing. That is too short for a steady state,
  and well under Liao et al.'s 115 persons per metre (25–36 here). Eight-walker runs last 4–9 s
  and are listed, not used.
- **The motivation is set by instruction.** The page says only what was expected of the
  instruction. No manipulation check is reported here.
