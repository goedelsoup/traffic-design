# trajectory-datasets

Connector stub. **Declared, not built.**

- **Source:** The highD, inD and rounD drone trajectory datasets (levelXdata)
- **Feeds:** `finding`, `behavior`, `interaction`

Reads per-frame road-user trajectories on highway segments, at intersections and at roundabouts, and returns the per-interaction data from which gap acceptance, turning speed and surrogate safety measures (post-encroachment time, time-to-collision) are derived. Licensing restricts redistribution, so offline fixtures must be synthetic or licence-cleared.

## Retrieval interface

`src/lib.rs` defines the contract: a query type, a record type, and a `Connector` trait whose
`fetch` returns records or an error. Per the crates conventions, the implementation must be
async-capable, cache locally, and fall back to committed fixtures in offline mode. Nothing here
fetches yet; there is no `crates/Cargo.toml` workspace, so CI does not build this crate.

Approved at bootstrap in [`.yidam/decisions/proposals.yml`](../../.yidam/decisions/proposals.yml).
