"""Server module that exposes the shared FastMCP instance.

Ensures all tool modules are imported so their @mcp.tool functions register.
"""

from __future__ import annotations

# ===============================================================
# resources/catalog (always available)
# ===============================================================
import gdal_mcp.resources.catalog.all  # noqa: F401
import gdal_mcp.resources.catalog.by_crs  # noqa: F401
import gdal_mcp.resources.catalog.summary  # noqa: F401
from gdal_mcp.app import mcp
from gdal_mcp.config import is_raster_tools_enabled, is_vector_tools_enabled
from gdal_mcp.middleware.paths import PathValidationMiddleware
from gdal_mcp.middleware.reflection_middleware import ReflectionMiddleware
from gdal_mcp.prompts import register_prompts

if is_raster_tools_enabled():
    import gdal_mcp.resources.catalog.raster  # noqa: F401

if is_vector_tools_enabled():
    import gdal_mcp.resources.catalog.vector  # noqa: F401

# ===============================================================
# resources/metadata
# ===============================================================
if is_raster_tools_enabled():
    import gdal_mcp.resources.metadata.band  # noqa: F401
    import gdal_mcp.resources.metadata.raster  # noqa: F401
    import gdal_mcp.resources.metadata.statistics  # noqa: F401

if is_vector_tools_enabled():
    import gdal_mcp.resources.metadata.vector  # noqa: F401

# ===============================================================
# tools
# ===============================================================
if is_raster_tools_enabled():
    import gdal_mcp.tools.raster.convert  # noqa: F401
    import gdal_mcp.tools.raster.info  # noqa: F401
    import gdal_mcp.tools.raster.reproject  # noqa: F401
    import gdal_mcp.tools.raster.stats  # noqa: F401

if is_vector_tools_enabled():
    import gdal_mcp.tools.vector.buffer  # noqa: F401
    import gdal_mcp.tools.vector.clip  # noqa: F401
    import gdal_mcp.tools.vector.convert  # noqa: F401
    import gdal_mcp.tools.vector.info  # noqa: F401
    import gdal_mcp.tools.vector.reproject  # noqa: F401
    import gdal_mcp.tools.vector.simplify  # noqa: F401

import gdal_mcp.tools.reflection.store_justification  # noqa: F401

# ===============================================================
# prompts
# ===============================================================
# Register prompts (the epistemic layer)
register_prompts(mcp)

# ===============================================================
# reflection system
# ===============================================================

# Register path validation middleware (security layer)
# This enforces workspace boundaries and prevents directory traversal
mcp.add_middleware(PathValidationMiddleware())

# Register reflection middleware (epistemic layer)
# This intercepts tool calls and checks for required justifications
mcp.add_middleware(ReflectionMiddleware())

__all__ = ["mcp"]
