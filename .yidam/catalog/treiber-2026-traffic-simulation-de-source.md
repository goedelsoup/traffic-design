---
name: "Treiber et al. — traffic-simulation.de source code, at d8966b40 (2026)"
description: "The JavaScript source of traffic-simulation.de, the interactive IDM and MOBIL simulator that Kesting, Treiber and Helbing 2007 cite, from the movsim/traffic-simulation-de repository at commit d8966b40 (29 October 2026). Read for the IDM's desired gap and its floors, the default IDM, MOBIL and truck values, the lane-change duration and the wait between changes, and the go-or-revert rule a vehicle without priority applies at a junction. A teaching simulator's defaults, set by its authors for display, not a calibration."
type: other
obtained: true
retrieved: 2026-11-10
location:
  - kind: url
    value: https://github.com/movsim/traffic-simulation-de/tree/d8966b408c63a465926a67316e377ea2e20db99d/js
    description: "the js directory at d8966b40, of which models.js (sha256 63e2d8dc…), control_gui.js (4af6a6f0…), road.js (327346e4…), vehicle.js (2336d0f9…) and intersection.js (5e033821…) were read"
---

Martin Treiber and contributors, traffic-simulation.de, JavaScript source, GitHub repository
movsim/traffic-simulation-de, master at commit d8966b408c63a465926a67316e377ea2e20db99d,
committed 2026-10-29. The author name is from the site and the MOBIL preprint's reference to
"Treiber 2006"; the repository names no license in the files read. Line numbers below are at
that commit. This is the website the MOBIL preprint cites for "an interactive simulation of the
Intelligent Driver Model (IDM) in combination with the lane-changing model MOBIL"
([Kesting, Treiber & Helbing 2007](kesting-treiber-helbing-2007-mobil.md)). The code of 2026 is
not the code of 2006, and the preprint does not say its runs used either.

## What was read

- **The IDM's desired gap** (models.js lines 181–183, `IDM.prototype.calcAccDet`).
  `sstar = s0 + Math.max(0., v*T + 0.5*v*(v-vl)/Math.sqrt(aeff*b))`, and the interaction term
  is `-aeff*Math.pow(sstar/Math.max(s, s0), 2)`. So the dynamic part of s* is floored at zero,
  and the gap in the denominator is floored at s0. The same two floors recur at lines 364–366
  and 513–517 in the code's other IDM-type models.
- **The IDM's free term above v0** (models.js lines 176–177). `accFree = (v<v0eff) ?
  aeff*(1-Math.pow(v/v0eff,4)) : aeff*(1-v/v0eff)`. Above the desired speed the free term is
  linear, not the power law. The exponent 4 is written into the code. The result is clipped at
  −bmax, 18 m/s² for the IDM (line 105). Acceleration noise is added except below s0
  (lines 157–159).
- **Default values** (control_gui.js lines 797–1067). The initial defaults, which "slider
  values" and scenario files override: IDM_v0 30 m/s, IDM_T 1.4 s, IDM_s0 2 m, IDM_a 0.3 m/s²,
  IDM_b 3 m/s²; truck speed limit 80 km/h; MOBIL_bThr 0.2 m/s², MOBIL_bBiasRight_car
  0.05 m/s², MOBIL_bBiasRight_truck 0.2 m/s², MOBIL_p 0.1, MOBIL_bSafe 4 m/s² ("if v to v0")
  and MOBIL_bSafeMax 17 m/s² ("if v to 0"); fracTruck 0.10.
- **Trucks** (control_gui.js lines 1066–1080, `updateModels`). factor_a_truck 0.8 and
  factor_T_truck 1.1: a truck's T is 1.1 times the car's, its a 0.8 times, its v0 the lesser of
  the car's and the truck limit, and s0 and b are the car's. Both cars and trucks are built as
  `new ACC(...)`, Kesting and Treiber's ACC model, not the plain IDM.
- **The city intersection scenario** (intersection.js lines 64–97). Main-road inflow 600
  veh/h, side road 400 veh/h with 35% turning right; IDM_v0 15 m/s, IDM_a 2.0 m/s², IDM_T
  1.0 s; car length 5 m and width 2.5 m, truck 10 m and 3 m, "all a bit oversize for
  visualisation"; lanes 3.0 m; fracTruck 0.15.
- **Lane-change duration** (vehicle.js lines 44–45). `this.dt_LC=4; // fixed vehicle
  property`, with `dt_afterLC`, the time since the last change. In road.js (lines 118–119)
  `this.waitTime=4; // waiting time after passive LC to do an active LC`, "similar value as
  default vehicle.dt_LC". A change is allowed only when the vehicle and both its new leader
  and new follower have dt_afterLC above waitTime (lines 1963, 2002–2003). How dt_LC enters
  the vehicle's motion beyond these checks was not traced.
- **Giving way at a junction** (road.js lines 2251–2266 and 2630–2685, `road.connect`). A
  vehicle approaching a connection anticipates over duAntic = 60 m and decides within
  duDecide = 10 m of it. bPrio = 0.5 m/s² is "max braking decel of the prio target vehs", and
  bSafe = 4 m/s² the "critical decel for reverting 'go' decisions". Where the target road has
  priority, the vehicle decides to go if the follower on that road would brake by no more
  than bPrio (accTargetFlw ≥ −bPrio), and reverts a go if that follower would then brake by
  more than its own b while the vehicle can still stop at less than bSafe. Toward a leader it
  goes only if its own braking stays within its b, and reverts beyond bSafe.

## Defects noticed

- These are a demonstrator's defaults. Several are set for display: the code calls its vehicle
  sizes oversize, and IDM_a of 0.3 m/s² is overridden in the scenarios read. None is fitted or
  compared to data in the files read.
- The cars and trucks drive by the ACC model, so the defaults are the ACC's inputs, not
  values tested with the IDM alone.
- The repository is live, and values can change between commits. Only d8966b40 was read.
- No license file was read, and none is named in the files read.
