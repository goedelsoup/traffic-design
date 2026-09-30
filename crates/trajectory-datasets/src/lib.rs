//! trajectory-datasets — connector stub. Source: The highD, inD and rounD drone trajectory datasets (levelXdata).
//! Feeds: finding, behavior, interaction. Declared, not built.

/// What to fetch.
#[derive(Debug, Clone)]
pub struct TrajectoryQuery {
    pub dataset: String,
    pub recording: u32,
}

/// One record as the source reports it, before it becomes a corpus node.
#[derive(Debug, Clone)]
pub struct Trajectory {
    pub track_id: u64,
    pub road_user_class: String,
    pub frames: Vec<(f64, f64, f64)>,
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
    fn fetch(&self, query: &TrajectoryQuery) -> Result<Vec<Trajectory>, FetchError>;
}
