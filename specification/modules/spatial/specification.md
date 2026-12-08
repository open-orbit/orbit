# Geospatial module draft

Version `0.2.0-draft.1`. Dependency: Core. A `frame` declares a horizontal,
projected CRS URI, `easting` followed by `northing`, and unit `m`. A `position`
binds an asset and frame to a point. A `workspace` defines a nonempty
axis-aligned rectangle using two ordered points in the same frame. Lower
bounds must be below upper bounds on both axes. Horizontal points and extents
refer to the same CRS as their declared frame. Consumers report missing frame
references and nonfinite coordinates.

Perform local-to-map transformations before publication. Retain the source
revision and document the transformation and independent control residual when
claiming field accuracy. The checker verifies shape, frame reference and
extent order. Its scope is horizontal. Geodetic coordinates, vertical datums,
coordinate epoch operations, arbitrary polygons and general transformations
remain separate proposals. See the [US notes](../../../docs/geospatial-us.md).

[Spatial schema](../../../schemas/0.2.0-draft.1/spatial.schema.json) ·
[Combined example](../../../examples/composed-twin/staging-site.json)
