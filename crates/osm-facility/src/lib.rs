//! osm-facility — connector stub. Source: OpenStreetMap (Overpass API).
//! Feeds: facility, design-element. Declared, not built.

/// What to fetch.
#[derive(Debug, Clone)]
pub struct BoundingBox {
    pub south: f64,
    pub west: f64,
    pub north: f64,
    pub east: f64,
}

/// One record as the source reports it, before it becomes a corpus node.
#[derive(Debug, Clone)]
pub struct FacilityGeometry {
    pub osm_id: i64,
    pub facility_type: String,
    pub elements: Vec<(String, String)>,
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
    fn fetch(&self, query: &BoundingBox) -> Result<Vec<FacilityGeometry>, FetchError>;
}
