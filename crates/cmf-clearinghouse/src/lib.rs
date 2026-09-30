//! cmf-clearinghouse — connector stub. Source: FHWA Crash Modification Factors Clearinghouse (cmfclearinghouse.fhwa.dot.gov).
//! Feeds: finding, mechanism, performance-measure. Declared, not built.

/// What to fetch.
#[derive(Debug, Clone)]
pub struct CmfQuery {
    pub countermeasure: Option<String>,
    pub min_star_rating: Option<u8>,
}

/// One record as the source reports it, before it becomes a corpus node.
#[derive(Debug, Clone)]
pub struct CmfRecord {
    pub countermeasure: String,
    pub cmf: f64,
    pub std_error: Option<f64>,
    pub crash_type: String,
    pub severity: String,
    pub star_rating: Option<u8>,
    pub jurisdiction: String,
    pub study: String,
}

/// Retrieval failed, or the connector is running offline with no fixture for the query.
#[derive(Debug)]
pub enum FetchError {
    Unavailable(String),
    NoFixture,
    NotImplemented,
}

/// The retrieval interface every implementation of this connector provides.
pub trait Connector {
    fn fetch(&self, query: &CmfQuery) -> Result<Vec<CmfRecord>, FetchError>;
}
