# ped-dynamics-archive

Connector stub. **Declared, not built.**

- **Source:** The Jülich Pedestrian Dynamics Data Archive (ped.fz-juelich.de/da)
- **Feeds:** `finding`, `flow-phenomenon`, `human-factor`

Fetches controlled pedestrian experiment data — bottlenecks, corridors, stairs, T-junctions — as trajectories plus experiment metadata, and returns the flow, density and specific-flow values that `finding` nodes quantify. It is the source against which `finding/bottleneck-specific-flow-experiments.yml` can be moved from `inference` to `verified`.

## Retrieval interface

`src/lib.rs` defines the contract: a query type, a record type, and a `Connector` trait whose
`fetch` returns records or an error. Per the crates conventions, the implementation must be
async-capable, cache locally, and fall back to committed fixtures in offline mode. Nothing here
fetches yet; there is no `crates/Cargo.toml` workspace, so CI does not build this crate.

Approved at bootstrap in [`.yidam/decisions/proposals.yml`](../../.yidam/decisions/proposals.yml).
