---
name: "Jülich Pedestrian Dynamics Data Archive — Bottleneck, Rotunde (2005): trajectories and run metadata for unidirectional flow through a 2.8 m bottleneck 0.8–1.2 m wide"
description: "The archive's trajectory files and run metadata for the experiment behind Seyfried et al. 2009, read by the ped-dynamics-archive connector; specific flow recomputed per run from crossing times at the bottleneck's mid-line."
type: dataset
obtained: true
retrieved: 2026-10-16
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.34735/ped.2005.2
    description: archive DOI for the experiment
  - kind: url
    value: https://ped.fz-juelich.de/da/doku.php?id=bottleneck1
    description: archive page, with the data table and file structure
  - kind: url
    value: http://ped.fz-juelich.de/experiments/2005.12.07_Juelich_Rotunde_Bottleneck/data/trajectories_txt.zip
    description: "trajectories, 15 runs, committed byte for byte as the connector's fixture (sha256 59b11bda…)"
  - kind: url
    value: http://ped.fz-juelich.de/experiments/2005.12.07_Juelich_Rotunde_Bottleneck/data/2005bottleneck1_metadata.json
    description: "run metadata, geometry and status per run, committed likewise (sha256 03d95ccf…)"
---

Forschungszentrum Jülich, Institute for Advanced Simulation 7, *Pedestrian Dynamics Data
Archive*: "Bottleneck, Rotunde", collected 7 December 2005 by Seyfried, Boltes, Steffen and
colleagues. The archive asks users to name the source.

## What was read

- **Trajectories.** One file per published run, named width_participants, with person id,
  time as second:frame at 25 frames per second, and x and y in metres. They cover the
  stretch inside the bottleneck, y from about 1.3 m to −0.4 m.
- **Metadata.** 24 listed runs:
  - 15 published runs: widths 0.8, 0.9, 1.0, 1.1 and 1.2 m, each with 20, 40 and 60 people.
  - 5 performed and then repeated. Two notes give the reason: "Bumblebee recording overwritten"
    and "Participants were pushing". The other three repeats are the first 0.8 m runs, with no
    note.
  - 4 single-walker runs.

  Each run gives the room polygon. The bottleneck runs from y = 1.7 m to y = −1.1 m, 2.8 m
  long, and walkers move toward −y.
- Computed by the [ped-dynamics-archive connector](../computed/ped-dynamics-archive.yml),
  offline, from the committed files.

## Specific flow at the bottleneck's mid-line, y = 0.3 m

J = N / Δt, from the first walker's crossing to the last, divided by the width. Persons per
metre per second.

| Width | N = 20 | N = 40 | N = 60 | Stated for N = 60 |
|---|---:|---:|---:|---:|
| 0.8 m | 1.868 | 1.766 | 1.607 | 1.61 |
| 0.9 m | 2.059 | 1.907 | 1.859 | 1.86 |
| 1.0 m | 2.188 | 2.083 | 1.897 | 1.90 |
| 1.1 m | 1.780 | 1.925 | 1.923 | 1.93 |
| 1.2 m | 2.315 | 1.807 | 1.970 | 1.97 |

Four of the five N = 60 values the finding quotes are reproduced within rounding. At 1.1 m
the recomputed 1.923 is 0.007 below the stated 1.93. Moving the line from y = 0.0 to 0.6 m
moves that value between 1.914 and 1.931. Least squares through the origin on the five
N = 60 flows gives a slope of 1.88, against the "1.9 b" line.

## Checks after the primary result

- **N / Δt, not (N − 1) / Δt.** The gap-based reading, (N − 1) / Δt, runs 1.58–1.94 at
  N = 60, below every stated value. The stated values match N / Δt, so that is how the
  paper's flows were read here.
- **Line position.** Across lines at y = 0.0, 0.3 and 0.6 m, no run's specific flow
  moves by more than 0.037.

## Defects noticed

- **Twenty and forty-person runs scatter.** At N = 20 the specific flow runs 1.78–2.32 with no
  order by width, since a short run's Δt is set by a few walkers. The finding quotes N = 60
  only.
- **The first 0.8 m runs were repeated without a recorded reason.**
- **Where the paper counted is not stated here.** The archive does not say which line the
  paper used, so the mid-line is this tally's choice.
- **The tables and figures in Seyfried 2009 were not re-read for this entry.** The comparison is
  against the values the corpus quotes from it.
