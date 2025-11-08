"""
Simple test client for OpenSearch FastMCP Server.

This script connects to the HTTP server and tests the get_indexes tool.
"""

import asyncio
import json

from fastmcp import Client


async def test_get_indexes():
    """Test the get_indexes tool."""
    print("🔌 Connecting to MCP server at http://localhost:8000/mcp...")

    client = Client("http://localhost:8000/mcp")

    try:
        async with client:
            print("✅ Connected!\n")

            # List available tools
            print("📋 Listing available tools...")
            tools = await client.list_tools()
            print(f"Available tools: {[t.name for t in tools]}\n")

            # Call get_indexes tool
            print("🔍 Calling get_indexes tool...")
            result = await client.call_tool("get_indexes", {})

            # Parse and display results
            data = json.loads(result.content[0].text)

            if data.get("success"):
                print(
                    f"\n✅ Success! Found {data['count']} indexes in your OpenSearch cluster:\n"
                )
                for idx in data["indexes"]:
                    print(f"  📦 {idx}")

                print(f"\n📊 Full response:")
                print(json.dumps(data, indent=2))
            else:
                print(f"\n❌ Error: {data.get('error')}")

    except Exception as e:
        print(f"\n❌ Error connecting to server: {e}")
        print("\n💡 Make sure the server is running:")
        print("   uv run python src/test_zed/server.py")


if __name__ == "__main__":
    asyncio.run(test_get_indexes())
