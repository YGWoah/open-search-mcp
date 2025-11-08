# OpenSearch FastMCP Server

A simple MCP server for OpenSearch that retrieves cluster indexes using FastMCP. Runs on HTTP by default.

## What It Does

This server exposes one tool: `get_indexes` - which returns all indexes in your OpenSearch cluster.

## Quick Start

### 1. Install Dependencies

```bash
cd test-zed
uv sync
```

### 2. Configure OpenSearch Connection

Create a `.env` file in the project root (if it doesn't exist):

```env
PORT=9200
URL=http://localhost:9200
SECURE=false
USERNAME=
PASSWORD=
```

**Configuration Options:**
- `URL` - Your OpenSearch cluster URL
- `PORT` - OpenSearch port (default: 9200)
- `SECURE` - Set to `true` for HTTPS, `false` for HTTP
- `USERNAME` - Optional: authentication username
- `PASSWORD` - Optional: authentication password

### 3. Run the Server

**Default: HTTP Transport (Recommended)**
```bash
uv run python src/test_zed/server.py
```

The server starts on **HTTP at port 8000** by default: `http://localhost:8000/mcp`

**Alternative Commands:**
```bash
# Using main.py
uv run python src/test_zed/main.py

# Using FastMCP CLI with custom port
fastmcp run src/test_zed/server.py:mcp --transport http --port 3000

# For stdio transport (local only)
fastmcp run src/test_zed/server.py:mcp --transport stdio
```

## Testing

### Quick Test with cURL
```bash
curl http://localhost:8000/health
```

### Test with Python Client

Once the server is running, test with a simple client:

```python
import asyncio
from fastmcp import Client

async def test():
    client = Client("http://localhost:8000/mcp")
    async with client:
        result = await client.call_tool("get_indexes", {})
        print(result.content[0].text)

asyncio.run(test())
```

## Tool Output Example

```json
{
  "success": true,
  "indexes": ["movies", "logs", "users"],
  "count": 3,
  "details": {
    "movies": {"aliases": {}},
    "logs": {"aliases": {}},
    "users": {"aliases": {}}
  }
}
```

## Project Structure

```
test-zed/
├── src/test_zed/
│   ├── __init__.py              # Package initialization
│   ├── server.py                # FastMCP server (main file)
│   ├── opensearch_client.py     # OpenSearch connection
│   └── main.py                  # Entry point
├── .env                         # Configuration (create this)
├── .env.example                 # Configuration template
├── pyproject.toml               # Dependencies
└── README.md                    # This file
```

## Troubleshooting

**OpenSearch Connection Error:**
- Make sure OpenSearch is running: `curl http://localhost:9200`
- Check your `.env` file has correct URL and PORT
- If using authentication, ensure USERNAME and PASSWORD are set

**Module Not Found:**
- Run `uv sync` to install dependencies
- Make sure you're in the `test-zed` directory

**Port 8000 Already in Use:**
- Change the port in `server.py`: modify `port=8000` to `port=3000`
- Or kill the process using port 8000

**Cannot Connect to localhost:8000:**
- Ensure the server is running first
- Check you're using the correct URL: `http://localhost:8000/mcp`

**Tool Not Working:**
- Check server logs for "✅ OpenSearch client initialized"
- Verify your OpenSearch cluster has indexes (create one: `curl -X PUT "http://localhost:9200/test-index"`)

## Deploy to FastMCP Cloud

1. Push this repo to GitHub
2. Go to [fastmcp.cloud](https://fastmcp.cloud)
3. Sign in with GitHub
4. Create new project with entrypoint: `src/test_zed/server.py:mcp`

Free for personal use!

## License

MIT