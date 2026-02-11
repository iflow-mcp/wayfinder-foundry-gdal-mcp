"""Metadata resource for vector datasets."""

from typing import Any

from gdal_mcp.app import mcp
from gdal_mcp.shared import vector


@mcp.resource("metadata://{file}/vector")
def get_vector_metadata(file: str) -> dict[str, Any]:
    """Get vector spatial properties (read-only).

    Returns driver, CRS, bounds, geometry types, feature count, and field
    schema. Used by AI during planning to understand dataset properties
    and choose appropriate operations.
    """
    return vector.info(file)
