# Display envelope contract

All input coordinates belong to the same local Cartesian coordinate space. GeoJSON geometry syntax is used as a transport container; these local coordinates are not a geographic CRS84 dataset. The properties explicitly identify local-planar coordinates. Convert through a separately specified CRS workflow before loading into systems that require geographic GeoJSON.

A polygon ring is closed in the GeoJSON artifact but the core vertex list has no repeated endpoint. Hull vertices run counterclockwise from the lexicographically smallest coordinate. Interior and intermediate collinear points are omitted from the hull and retained in the coordinate review. Degenerate clouds remain Point, LineString or null geometries.

The hull is a visualization approximation and may span unsurveyed or inaccessible regions. Area uses local square units. No accessibility or service-area conclusion follows from these artifacts.
