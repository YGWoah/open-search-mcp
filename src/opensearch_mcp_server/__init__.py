"""
test-zed: An MCP server for OpenSearch cluster management

A FastMCP server that provides tools for managing and querying OpenSearch clusters.
"""

__version__ = "0.1.0"

from .opensearch_client import OpenSearchClient
from .server import mcp

__all__ = [
    "OpenSearchClient",
    "mcp",
    "__version__",
]
