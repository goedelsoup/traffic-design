# osm-facility

Connector stub. **Declared, not built.**

- **Source:** OpenStreetMap (Overpass API)
- **Feeds:** `facility`, `design-element`

Fetches the tagged geometry of a real place — lanes, crossings, kerbs, traffic signals, steps — and returns it as a candidate `facility` with its `design-element`s, so scenarios can be based on real sites. OSM tagging is volunteer-maintained and incomplete; dimensions such as corner radius are rarely tagged and must be measured or computed.

## Retrieval interface

`src/lib.rs` defines the contract: a query type, a record type, and a `Connector` trait whose
`fetch` returns records or an error. Per the crates conventions, the implementation must be
async-capable, cache locally, and fall back to committed fixtures in offline mode. Nothing here
fetches yet; there is no `crates/Cargo.toml` workspace, so CI does not build this crate.

Approved at bootstrap in [`.yidam/decisions/proposals.yml`](../../.yidam/decisions/proposals.yml).
