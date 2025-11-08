"""
Main entry point for the OpenSearch FastMCP server.
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from opensearch_mcp_server.server import mcp

if __name__ == "__main__":
    mcp.run(transport="sse", host="127.0.0.1", port=8000)
