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


@mcp.tool()
def create_index(index_name: str, mappings: str = "{}") -> str:
    """
    Create a new index in the OpenSearch cluster.

    Args:
        index_name: Name of the index to create
        mappings: Optional JSON string of mappings for the index (default: {})

    Returns a JSON string containing:
    - success: boolean indicating if the operation succeeded
    - acknowledged: whether the index was created
    - index: name of the created index
    """
    if not client:
        return json.dumps(
            {"success": False, "error": "OpenSearch client not initialized"}
        )

    try:
        mappings_dict = json.loads(mappings) if mappings != "{}" else None
        response = client.create_index(index_name, mappings_dict)
        return json.dumps(
            {
                "success": True,
                "acknowledged": response.get("acknowledged", False),
                "index": response.get("index", index_name),
                "response": response,
            },
            indent=2,
        )
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)})


@mcp.tool()
def insert_data(index_name: str, document: str, doc_id: str = "") -> str:
    """
    Insert a document into an OpenSearch index.

    Args:
        index_name: Name of the index to insert into
        document: JSON string of the document to insert
        doc_id: Optional document ID (auto-generated if not provided)

    Returns a JSON string containing:
    - success: boolean indicating if the operation succeeded
    - result: result of the operation (created/updated)
    - _id: ID of the inserted document
    - _index: name of the index
    """
    if not client:
        return json.dumps(
            {"success": False, "error": "OpenSearch client not initialized"}
        )

    try:
        doc_dict = json.loads(document)
        doc_id_val = doc_id if doc_id else None
        response = client.insert_document(index_name, doc_dict, doc_id_val)
        return json.dumps(
            {
                "success": True,
                "result": response.get("result", "unknown"),
                "_id": response.get("_id"),
                "_index": response.get("_index"),
                "response": response,
            },
            indent=2,
        )
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)})


@mcp.tool()
def get_data(index_name: str, doc_id: str = "", query: str = "", size: int = 10) -> str:
    """
    Get data from an OpenSearch index. Can retrieve a specific document by ID or search.

    Args:
        index_name: Name of the index to query
        doc_id: Optional document ID to retrieve a specific document
        query: Optional JSON string for search query (if doc_id not provided)
        size: Number of results to return for search (default: 10)

    Returns a JSON string containing:
    - success: boolean indicating if the operation succeeded
    - For get by ID: the document data
    - For search: hits array with matching documents
    """
    if not client:
        return json.dumps(
            {"success": False, "error": "OpenSearch client not initialized"}
        )

    try:
        if doc_id:
            # Get specific document by ID
            response = client.get_document(index_name, doc_id)
            return json.dumps(
                {
                    "success": True,
                    "found": response.get("found", False),
                    "_id": response.get("_id"),
                    "_index": response.get("_index"),
                    "_source": response.get("_source", {}),
                },
                indent=2,
            )
        else:
            # Search documents
            query_dict = json.loads(query) if query else None
            response = client.search_documents(index_name, query_dict, size)
            hits = response.get("hits", {}).get("hits", [])
            return json.dumps(
                {
                    "success": True,
                    "total": response.get("hits", {}).get("total", {}).get("value", 0),
                    "count": len(hits),
                    "hits": [
                        {
                            "_id": hit.get("_id"),
                            "_index": hit.get("_index"),
                            "_score": hit.get("_score"),
                            "_source": hit.get("_source", {}),
                        }
                        for hit in hits
                    ],
                },
                indent=2,
            )
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)})


if __name__ == "__main__":
    mcp.run(transport="sse", host="127.0.0.1", port=8000)
    # mcp.run()  # Uses STDIO transport by default
