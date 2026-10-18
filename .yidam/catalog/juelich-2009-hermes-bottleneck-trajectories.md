---
name: "Jülich Pedestrian Dynamics Data Archive — Pedestrian flow through a bottleneck, HERMES (2009): trajectories and run metadata for exits 2.4–5.0 m wide"
description: "The archive's trajectory files and run metadata for the wide-exit experiment Liao et al. 2014 and 2016 call AO, read by the ped-dynamics-archive connector; crossing times kept as a compact fixture and specific flow recomputed per run at the exit's middle."
type: dataset
obtained: true
retrieved: 2026-10-18
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.34735/ped.2009.6
    description: archive DOI for the experiment
  - kind: url
    value: https://ped.fz-juelich.de/da/doku.php?id=hermes_bottleneck
    description: archive page, with the data table
  - kind: url
    value: http://ped.fz-juelich.de/experiments/2009.05.12_Duesseldorf_Messe_Hermes/data/zip/2009bottleneck_trajectories_txt.zip
    description: "trajectories, 5,734,950 bytes (sha256 b77d92ba…), read at fetch and reduced to crossing times"
  - kind: url
    value: http://ped.fz-juelich.de/experiments/2009.05.12_Duesseldorf_Messe_Hermes/data/zip/2009bottleneck_metadata.json
    description: "run metadata with WKT geometry, 8,278 bytes (sha256 2e3caed6…), read at fetch"
---

Forschungszentrum Jülich, Institute for Advanced Simulation 7, *Pedestrian Dynamics Data
Archive*: "Pedestrian flow through a bottleneck", run in the Exhibition Hall, Düsseldorf, in
May 2009 as part of the BMBF-funded HERMES project. "The participants were waiting in front of
the bottleneck inside the marked radii based on the color of their shirt. On command they were
asked to walk through the bottleneck".

## What was read

- **Trajectories.** One file per run, with person id, frame at 16 frames per second, and x, y
  and z in centimetres. Walkers move toward −y through an exit 1 m long, from y = 0.5 to
  −0.5 m.
- **Metadata.** Five runs, ao-240-400 to ao-500-400, at exit widths 2.4, 3.0, 3.6, 4.4 and
  5.0 m. The walls are WKT polygons. The opening's lateral bounds are read from the left
  wall's inner edge plus the width.
- **Kept.** At fetch, each walker's first crossing of y = 0.4, 0.0 and −0.4 m, within the
  opening plus 0.2 m, is kept in `fixtures/ped-dynamics-archive/ao2009/crossings.json`.
- Computed by the [ped-dynamics-archive connector](../computed/ped-dynamics-archive.yml).

## Specific flow at the exit's middle, y = 0

Same measures as for [the 2006 Caserne data](juelich-2006-caserne-bottleneck-trajectories.md).

| Width | Tracks | Crossed | N / b | J / b | Middle 80% | Lines 0.4 to −0.4 m |
|---|---:|---:|---:|---:|---:|---|
| 2.4 m | 352 | 350 | 146 | 2.420 | 2.523 | 2.395–2.427 |
| 3.0 m | 348 | 348 | 116 | 2.238 | 2.386 | 2.227–2.250 |
| 3.6 m | 350 | 349 | 97 | 2.345 | 2.487 | 2.315–2.369 |
| 4.4 m | 350 | 348 | 79 | 2.173 | 2.474 | 2.166–2.179 |
| 5.0 m | 348 | 348 | 70 | 2.324 | 2.747 | 2.299–2.347 |

Least squares through the origin on the five flows gives 2.284.

## Defects noticed

- **Run names say 400; about 350 are tracked.** Liao et al. give N = 350.
- **The middle 80% sits well above J / b at the wider exits.** At 5.0 m it is 2.747 against
  2.324. The start and end of a short run weigh more there. Fewer than 115 persons per metre
  arrive at 3.6 m and wider, which is below Liao et al.'s steady-state threshold.
- **Liao et al.'s UO series is not in the archive.** Their third data set cannot be recomputed.
