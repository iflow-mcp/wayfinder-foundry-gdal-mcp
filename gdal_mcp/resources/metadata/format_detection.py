"""Metadata resource for dataset format information."""

from typing import Any

from fastmcp.exceptions import ToolError

from gdal_mcp.app import mcp
from gdal_mcp.shared.metadata.format_detection import read_format_metadata


@mcp.resource("metadata://{file}/format")
def get_format_metadata(file: str) -> dict[str, Any]:
    """Return driver and format characteristics for a dataset."""
    try:
        return read_format_metadata(file)
    except FileNotFoundError as exc:
        raise ToolError(f"File not found: {file}") from exc
