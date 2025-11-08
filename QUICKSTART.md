# QuickStart Guide - OpenSearch FastMCP Server

Get your OpenSearch MCP server running in 3 minutes!

## Prerequisites

- Python 3.11+
- OpenSearch running (local or remote)
- `uv` package manager installed

## Step 1: Install Dependencies

```bash
cd test-zed
uv sync
```

This installs:
- `fastmcp` - MCP server framework
- `opensearch-py` - OpenSearch client
- `python-dotenv` - Environment variables

## Step 2: Configure OpenSearch Connection

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` with your OpenSearch details:

```env
PORT=9200
URL=http://localhost:9200
SECURE=false
USERNAME=
PASSWORD=
```

**For local OpenSearch (default):**
```env
PORT=9200
URL=http://localhost:9200
SECURE=false
USERNAME=
PASSWORD=
```

**For secure OpenSearch with authentication:**
```env
PORT=9200
URL=https://your-opensearch-cluster.com
SECURE=true
USERNAME=admin
PASSWORD=your_password
```

## Step 3: Run the Server

### Default: HTTP Transport (Recommended)

```bash
uv run python src/test_zed/server.py
```

The server starts on **HTTP at port 8000** by default. You should see:
```
✅ OpenSearch client initialized successfully!
Connected to OpenSearch: 2.x.x
Server running at http://localhost:8000
```

Server is available at: **`http://localhost:8000/mcp`**

### Alternative Commands

```bash
# Using main.py entry point
uv run python src/test_zed/main.py

# Using FastMCP CLI with custom port
fastmcp run src/test_zed/server.py:mcp --transport http --port 3000

# For stdio transport (local MCP clients only)
fastmcp run src/test_zed/server.py:mcp --transport stdio
```

## Step 4: Test the Server

### Quick Test with cURL

```bash
curl http://localhost:8000/health
```

### Testing with Python Client

Create a test file `test_client.py`:

```python
import asyncio
import json
from fastmcp import Client

async def test_get_indexes():
    # Connect to HTTP server
    client = Client("http://localhost:8000/mcp")
    async with client:
        # List available tools
        tools = await client.list_tools()
        print("Available tools:", [t.name for t in tools])
        
        # Call get_indexes tool
        result = await client.call_tool("get_indexes", {})
        data = json.loads(result.content[0].text)
        
        print(f"\n✅ Success! Found {data['count']} indexes:")
        for idx in data['indexes']:
            print(f"  - {idx}")

asyncio.run(test_get_indexes())
```

Run it:
```bash
uv run python test_client.py
```

### Expected Output

```json
{
  "success": true,
  "indexes": [
    "movies",
    "users",
    "logs"
  ],
  "count": 3,
  "details": {
    "movies": {
      "aliases": {}
    },
    "users": {
      "aliases": {}
    },
    "logs": {
      "aliases": {}
    }
  }
}
```

## Troubleshooting

### Issue: "Failed to connect to OpenSearch"

**Solution:**
1. Check if OpenSearch is running:
   ```bash
   curl http://localhost:9200
   ```
2. Verify `.env` has correct URL and PORT
3. If using authentication, check USERNAME and PASSWORD

### Issue: "ModuleNotFoundError: No module named 'fastmcp'"

**Solution:**
```bash
uv sync
```

### Issue: "Client not initialized"

**Solution:**
- Server failed to connect to OpenSearch on startup
- Check the error message printed when server starts
- Fix `.env` configuration and restart

### Issue: "Address already in use" or Port 8000 taken

**Solution:**
- Change the port in `server.py`: modify `port=8000` to `port=3000`
- Or kill the process using port 8000:
  ```bash
  lsof -ti:8000 | xargs kill -9
  ```

### Issue: No indexes returned

**Solution:**
- Your OpenSearch cluster might be empty
- Create a test index:
  ```bash
  curl -X PUT "http://localhost:9200/test-index"
  ```
- Run the server again

### Issue: Cannot connect to localhost:8000

**Solution:**
- Make sure the server is running first
- Check you're using the correct URL: `http://localhost:8000/mcp`
- Verify port 8000 is not blocked by firewall

## Next Steps

- **Add More Tools**: Edit `src/test_zed/server.py` and add more `@mcp.tool()` decorated functions
- **Deploy to FastMCP Cloud**: Push to GitHub and deploy at [fastmcp.cloud](https://fastmcp.cloud)
- **Integrate with AI Assistants**: Use your MCP server with Claude Desktop, Cursor, or other MCP clients

## Common Commands Reference

```bash
# Install dependencies
uv sync

# Run server (HTTP on port 8000 - default)
uv run python src/test_zed/server.py

# Run with custom port
fastmcp run src/test_zed/server.py:mcp --transport http --port 3000

# Run with stdio transport
fastmcp run src/test_zed/server.py:mcp --transport stdio

# Test the server
curl http://localhost:8000/health

# Format code
uv run black src/

# Lint code
uv run ruff check src/

# Run tests
uv run pytest
```

## Understanding the Code

The server consists of just a few key parts:

1. **Client Initialization** (`server.py` lines 15-24):
   - Loads `.env` configuration
   - Creates OpenSearch client at module load
   - Handles connection errors gracefully

2. **Tool Definition** (`server.py` lines 27-56):
   - `@mcp.tool()` decorator registers the function
   - Tool calls `client.get_indices()` from OpenSearch
   - Returns JSON-formatted response

3. **OpenSearch Client** (`opensearch_client.py`):
   - Reads configuration from environment variables
   - Connects to OpenSearch cluster
   - Provides `get_indices()` method

That's it! The server is intentionally simple and easy to extend.

## Support

- **FastMCP Docs**: https://gofastmcp.com
- **OpenSearch Docs**: https://opensearch.org/docs
- **Issues**: Create an issue in your project repository