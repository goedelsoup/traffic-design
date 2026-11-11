---
name: "Daganzo 1994 — The Cell Transmission Model: network traffic"
description: "California PATH working paper UCB-ITS-PWP-94-12, the working form of Daganzo's 1995 Transportation Research B paper. Extends the cell transmission model to networks of three-legged junctions: sending and receiving functions, merges that share a downstream cell's room by priority constants p, diverges that hold all traffic behind a blocked branch (FIFO), a signal as p switching between 0 and 1, and cell occupancies kept by destination and time waited for known routes. No field data. Read in full from the eScholarship scan, its equations checked on the rendered pages."
type: report
obtained: true
retrieved: 2026-11-10
location:
  - kind: url
    value: https://escholarship.org/uc/item/9pz309w7
    description: "eScholarship item, a mechanical scan of the August 1994 PATH working paper, 24 pages as read (sha256 12334e8ee503839d…)"
  - kind: identifier
    value: doi:10.1016/0191-2615(94)00022-R
    description: "the journal version, Transportation Research Part B 29(2) 79–93 (1995), not read"
---

C. F. Daganzo, "The Cell Transmission Model: Network Traffic." California PATH Working Paper
UCB-ITS-PWP-94-12, Institute of Transportation Studies, University of California, Berkeley,
August 1994. Page numbers below are the paper's own. The journal version, "The cell
transmission model, part II: Network traffic", TR-B 29(2) 79–93, is from Crossref (resolved
2026-11-10).

## What was read

The whole paper. Equations 3, 4, 7, 8 and 9 are set as images that the text layer dropped, and
were read from pages 7, 9, 10 and 11 rendered at 110 dpi.

- **Scope** (abstract, pp. ii–iii). "Three-legged junctions", "a time-varying origin-destination
  table", turning proportions known or, failing that, best routes known. The cells represent
  "freeway segments". "Validation efforts are currently under way; they seem to indicate that
  the predictions of the theory are weakest near congested exit ramps, but the results are
  still preliminary." Cells "e.g. 1 Km long" might serve on long homogeneous segments, and
  "shorter cells (e.g. 100 m long) on ramps and interchanges" (p. iii).
- **The link** (pp. 3–4). The equation of state q = min{vk, q_max, w(k_j − k)}, where v, q_max,
  w and k_j are "the free-flow speed, the maximum flow (or capacity), the speed with which
  disturbances propagate backward when traffic is congested (the backward wave speed), and the
  maximum (or jam) density". δ = w/v. A footnote restates Part I's α: δ = 1 if
  n_{i−1}(t) ≤ Q(t) and w/v otherwise (p. 4).
- **Cell throughput** (p. 5). Q is redefined as the maximum flow through a cell, so that the
  most that can flow from i−1 to i is min{Q_{i−1}, Q_i}.
- **Sending and receiving** (p. 7, Eqs. 3–4). S_I(t) = min{Q_I, n_I} and R_I(t) =
  min{Q_I, δ_I[N_I − n_I]}, "the maximum flows that can be sent and received by cell I", and
  y_k(t) = min{S_Bk, R_Ek} for an ordinary link from cell Bk to cell Ek. When S_Bk < R_Ek the
  flow "is dictated by upstream traffic conditions", otherwise by downstream ones.
- **Merges** (pp. 8–10, Eqs. 6–7). If R_Ek > S_Bk + S_Ck, both approaches send all they can
  (7a). Otherwise y_k = mid{S_Bk, R_Ek − S_Ck, p_k·R_Ek} and y_ck = mid{S_Ck, R_Ek − S_Bk,
  p_ck·R_Ek}, with p_k + p_ck = 1 (7b). "The constants 'p' are characteristics of the
  intersection that capture any priorities." If one approach runs out within the tick, "the
  remaining vehicles to advance will come from its complementary approach" (p. 9).
- **Signals** (p. 10, Eq. 8). "A time-dependent 'p' to simulate traffic signals": p_k
  "would alternate between 0 and 1 after a suitable number of clock ticks". Because a signal
  "may not allow traffic from the blocked approach to enter the merge, even when the other
  approach is idle", y_k = 0 if p_k = 0 and min{R_Ek, S_Bk} if p_k = 1. "A variation on (8)
  would apply if the secondary flow is not totally interrupted when the high priority flow is
  low (e.g. as when right turns are allowed on red)." No such variation is given: "we will not
  give here an extensive set of recipes for many forms of control; this may be attempted in
  the future" (p. 11). If the p's depend on upstream occupancies, "traffic actuated control
  strategies could also be simulated".
- **Diverges** (p. 11, Eq. 9). With exogenous proportions β_Ek + β_Ck = 1, y_k = β_Ek·y_Bk,
  y_ck = β_Ck·y_Bk, and y_Bk is the largest flow with y_Bk ≤ S_Bk, β_Ek·y_Bk ≤ R_Ek and
  β_Ck·y_Bk ≤ R_Ck, so y_Bk = min{S_Bk, R_Ek/β_Ek, R_Ck/β_Ck} (9b). "All the flow is restricted
  if either one of the diverging branches is unable to accommodate its allocation of flow",
  which "implies that vehicles at the diverge (and indeed through the network) are served in a
  first-in-first out (FIFO) sequence". Footnote 9: in reality the blockage "does not occur
  instantaneously", and through lanes upstream of a blocked exit run less dense than the exit
  lanes.
- **Known routes** (pp. 12–15). Occupancies kept by destination d and time waited τ, so that
  vehicles waiting longest advance first; turning shares at diverges then follow from the
  destination mix of the vehicles ready to advance.
- **Cost** (pp. iii, 15). Memory and run time "about an order of magnitude" above a static
  assignment on the same network.

## Defects noticed

- The junctions are freeway merges and diverges. Equation 8 is the only signal rule, and it has
  no lost time: a released approach sends min{R, S} from the first tick of its green. (Reader's
  inference, from Eq. 8.)
- Permissive movements, right turn on red and conflicting crossing flows at a four-legged
  junction are not modelled; the paper names the first two as needing "a variation" it does
  not give.
- The journal version was not read; differences from the working paper are not known.
