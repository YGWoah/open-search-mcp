"""
Simple FastMCP server for OpenSearch cluster management.
"""

import json

from dotenv import load_dotenv
from fastmcp import FastMCP

from .opensearch_client import OpenSearchClient

# Load environment variables
load_dotenv()

# Initialize FastMCP server
mcp = FastMCP("OpenSearch MCP Server")

# Initialize OpenSearch client at module level
try:
    client = OpenSearchClient()
    print("✅ OpenSearch client initialized successfully!")
except Exception as e:
    print(f"⚠️  Warning: Could not connect to OpenSearch: {e}")
    client = None


@mcp.tool()
def get_indexes() -> str:
    """
    Get all indexes from the OpenSearch cluster.

    Returns a JSON string containing:
    - success: boolean indicating if the operation succeeded
    - indexes: list of index names
    - count: number of indexes
    - details: full index details with aliases
    """
    if not client:
        return json.dumps(
            {"success": False, "error": "OpenSearch client not initialized"}
        )

    try:
        indices = client.get_indices()
        result = {
            "success": True,
            "indexes": list(indices.keys()),
            "count": len(indices),
            "details": indices,
        }
        return json.dumps(result, indent=2)
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)})


if __name__ == "__main__":
    mcp.run(transport="sse", host="127.0.0.1", port=8000)
    # mcp.run()  # Uses STDIO transport by default
