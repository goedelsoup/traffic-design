//! ped-dynamics-archive — connector stub. Source: The Jülich Pedestrian Dynamics Data Archive (ped.fz-juelich.de/da).
//! Feeds: finding, flow-phenomenon, human-factor. Declared, not built.

/// What to fetch.
#[derive(Debug, Clone)]
pub struct ExperimentQuery {
    pub geometry: Option<String>,
}

/// One record as the source reports it, before it becomes a corpus node.
#[derive(Debug, Clone)]
pub struct Experiment {
    pub name: String,
    pub geometry: String,
    pub width_m: Option<f64>,
    pub participants: u32,
    pub specific_flow: Option<f64>,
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
    fn fetch(&self, query: &ExperimentQuery) -> Result<Vec<Experiment>, FetchError>;
}
