# cmf-clearinghouse

Connector stub. **Declared, not built.**

- **Source:** FHWA Crash Modification Factors Clearinghouse (cmfclearinghouse.fhwa.dot.gov)
- **Feeds:** `finding`, `mechanism`, `performance-measure`

Fetches crash modification factor records — countermeasure, CMF value, standard error, crash type and severity, site conditions, star quality rating — and returns them as candidate `finding` nodes, each tagged with the jurisdiction the study came from. The registry is US-weighted, so the jurisdiction tag is not optional.

## Retrieval interface

`src/lib.rs` defines the contract: a query type, a record type, and a `Connector` trait whose
`fetch` returns records or an error. Per the crates conventions, the implementation must be
async-capable, cache locally, and fall back to committed fixtures in offline mode. Nothing here
fetches yet; there is no `crates/Cargo.toml` workspace, so CI does not build this crate.

Approved at bootstrap in [`.yidam/decisions/proposals.yml`](../../.yidam/decisions/proposals.yml).
