# 🚀 OpenSearch FastMCP Server - Ready to Run!

## ✅ Your Repository is Fixed and Ready!

Everything has been set up correctly. The server runs on **HTTP by default** at `http://localhost:8000/mcp`

---

## 📋 Quick Setup (First Time Only)

### 1. Install Dependencies
```bash
cd test-zed
uv sync
```

### 2. Configure OpenSearch Connection
Make sure you have a `.env` file in the project root with your OpenSearch settings:

```env
PORT=9200
URL=http://localhost:9200
SECURE=false
USERNAME=
PASSWORD=
```

If the `.env` file doesn't exist, copy from the example:
```bash
cp .env.example .env
```

Then edit it with your actual OpenSearch connection details.

---

## 🎯 The Command to Run the Server

**Run this command:**

```bash
uv run python src/test_zed/server.py
```

The server will start on **HTTP at port 8000** by default.

**Alternative commands:**

```bash
# Using main.py entry point
uv run python src/test_zed/main.py

# Using FastMCP CLI (still defaults to HTTP on port 8000)
fastmcp run src/test_zed/server.py:mcp --transport http --port 8000

# Custom port
fastmcp run src/test_zed/server.py:mcp --transport http --port 3000
```

---

## ✨ What You'll See

When the server starts successfully, you should see:

```
✅ OpenSearch client initialized successfully!
Connected to OpenSearch: 2.x.x
Server running at http://localhost:8000
```

The server is now accessible at: **`http://localhost:8000/mcp`**

---

## 🧪 Testing the Server

### Quick Test with cURL

```bash
curl http://localhost:8000/health
```

### Test with Python Client

Create a test file `test_client.py`:

```python
import asyncio
import json
from fastmcp import Client

async def test():
    # Connect to the HTTP server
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

asyncio.run(test())
```

Run it:
```bash
uv run python test_client.py
```

---

## 🛠️ Available Tool

**`get_indexes`** - Returns all indexes in your OpenSearch cluster

Example output:
```json
{
  "success": true,
  "indexes": ["movies", "users", "logs"],
  "count": 3,
  "details": {
    "movies": {"aliases": {}},
    "users": {"aliases": {}},
    "logs": {"aliases": {}}
  }
}
```

---

## 🔧 What Was Fixed

1. ✅ Removed conflicting dependencies (old `mcp` library)
2. ✅ Fixed imports and exports in `__init__.py`
3. ✅ Simplified server initialization (no startup hooks needed)
4. ✅ Removed unused tools directory
5. ✅ **Set HTTP as default transport (port 8000)**
6. ✅ Updated all documentation
7. ✅ Fixed all code diagnostics (0 errors, 0 warnings)

---

## 📁 Project Structure

```
test-zed/
├── src/test_zed/
│   ├── server.py              # ← Main FastMCP server (HTTP on port 8000)
│   ├── opensearch_client.py   # ← OpenSearch connection
│   ├── __init__.py
│   └── main.py
├── .env                       # ← Your config (create if missing)
├── pyproject.toml             # ← Dependencies
├── RUN_ME.md                  # ← This file!
├── QUICKSTART.md              # ← Detailed guide
└── README.md                  # ← Full documentation
```

---

## ⚠️ Troubleshooting

**"Failed to connect to OpenSearch"**
- Make sure OpenSearch is running: `curl http://localhost:9200`
- Check your `.env` file has correct URL and PORT

**"ModuleNotFoundError"**
- Run: `uv sync`

**"Address already in use"**
- Port 8000 is already taken
- Run on different port: Change `port=8000` to `port=3000` in `server.py`
- Or kill the process using port 8000

**"No indexes returned"**
- Your OpenSearch cluster might be empty
- Create a test index: `curl -X PUT "http://localhost:9200/test-index"`

**"Connection refused to localhost:8000"**
- Make sure the server is running
- Check you're using the correct URL: `http://localhost:8000/mcp`

---

## 🎓 Learn More

- See `QUICKSTART.md` for detailed step-by-step guide
- See `README.md` for full documentation
- Visit https://gofastmcp.com for FastMCP docs

---

## 🎉 That's It!

Your server is ready to go. Just run:

```bash
uv run python src/test_zed/server.py
```

Then access it at: **`http://localhost:8000/mcp`**

Happy coding! 🚀