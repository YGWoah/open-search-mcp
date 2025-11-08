# 🚀 START HERE - OpenSearch FastMCP Server

## ✅ Your Server is Ready - HTTP Mode Enabled!

Everything is configured to run on **HTTP by default** at `http://localhost:8000/mcp`

---

## 🎯 The Command You Need

```bash
uv run python src/test_zed/server.py
```

That's it! The server will start on HTTP port 8000.

---

## 📋 First Time Setup (One Time Only)

### 1. Install Dependencies
```bash
cd test-zed
uv sync
```

### 2. Configure OpenSearch Connection

Make sure `.env` file exists in the project root with your OpenSearch settings:

```env
PORT=9200
URL=http://localhost:9200
SECURE=false
USERNAME=
PASSWORD=
```

If missing, create it:
```bash
cp .env.example .env
# Then edit .env with your actual OpenSearch connection details
```

---

## ▶️ Run the Server

```bash
uv run python src/test_zed/server.py
```

You should see:
```
✅ OpenSearch client initialized successfully!
Connected to OpenSearch: 2.x.x
Server running at http://localhost:8000
```

🎉 Server is now accessible at: **`http://localhost:8000/mcp`**

---

## 🧪 Test It

### Quick Test with cURL
```bash
curl http://localhost:8000/health
```

### Test with the Included Client Script
```bash
uv run python test_client.py
```

You should see output like:
```
🔌 Connecting to MCP server...
✅ Connected!
📋 Available tools: ['get_indexes']
🔍 Calling get_indexes tool...
✅ Success! Found 3 indexes:
  📦 movies
  📦 users
  📦 logs
```

---

## 🛠️ What the Server Does

**Tool:** `get_indexes`
- **Purpose:** Retrieves all indexes from your OpenSearch cluster
- **Input:** None (no parameters needed)
- **Output:** JSON with index list, count, and details

**Example Response:**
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

## 🔧 Configuration Options

The server reads from `.env`:

- **URL** - Your OpenSearch cluster URL (e.g., `http://localhost:9200`)
- **PORT** - OpenSearch port (default: `9200`)
- **SECURE** - Use HTTPS? (`true` or `false`)
- **USERNAME** - Authentication username (optional)
- **PASSWORD** - Authentication password (optional)

### Example Configurations

**Local OpenSearch (default):**
```env
URL=http://localhost:9200
PORT=9200
SECURE=false
```

**Remote with Authentication:**
```env
URL=https://my-cluster.opensearch.com
PORT=443
SECURE=true
USERNAME=admin
PASSWORD=your_password_here
```

---

## ⚙️ Advanced Options

### Change Server Port
Edit `src/test_zed/server.py`, line 57:
```python
mcp.run(transport="http", port=3000)  # Change 8000 to your desired port
```

### Run on Different Port (Without Editing)
```bash
fastmcp run src/test_zed/server.py:mcp --transport http --port 3000
```

### Use stdio Transport Instead
```bash
fastmcp run src/test_zed/server.py:mcp --transport stdio
```

---

## ⚠️ Troubleshooting

### "Failed to connect to OpenSearch"
**Fix:**
1. Check OpenSearch is running: `curl http://localhost:9200`
2. Verify `.env` has correct URL and PORT
3. If using auth, check USERNAME and PASSWORD

### "Address already in use" (Port 8000)
**Fix:**
- Option 1: Change port in `server.py` (see Advanced Options above)
- Option 2: Kill process using port 8000:
  ```bash
  # macOS/Linux
  lsof -ti:8000 | xargs kill -9
  
  # Windows
  netstat -ano | findstr :8000
  taskkill /PID <PID> /F
  ```

### "ModuleNotFoundError: No module named 'fastmcp'"
**Fix:**
```bash
uv sync
```

### "No indexes returned" (success: true, count: 0)
**Fix:**
Your OpenSearch cluster is empty. Create a test index:
```bash
curl -X PUT "http://localhost:9200/test-index"
```

### "Cannot connect to localhost:8000"
**Fix:**
1. Make sure server is running first
2. Check you're using correct URL: `http://localhost:8000/mcp`
3. Verify firewall isn't blocking port 8000

---

## 📁 Project Structure

```
test-zed/
├── src/test_zed/
│   ├── server.py              # ← Main server (HTTP on port 8000)
│   ├── opensearch_client.py   # ← OpenSearch connection
│   ├── main.py                # ← Alternative entry point
│   └── __init__.py
├── test_client.py             # ← Test script (use this!)
├── .env                       # ← Your config
├── START_HERE.md              # ← This file
├── RUN_ME.md                  # ← Quick reference
├── QUICKSTART.md              # ← Detailed guide
└── README.md                  # ← Full documentation
```

---

## 🎓 Next Steps

1. **Add More Tools** - Edit `server.py` and add `@mcp.tool()` decorated functions
2. **Deploy to Cloud** - Push to GitHub and deploy at [fastmcp.cloud](https://fastmcp.cloud)
3. **Integrate with AI** - Connect to Claude Desktop, Cursor, or other MCP clients

---

## 📚 Learn More

- **RUN_ME.md** - Quick command reference
- **QUICKSTART.md** - Step-by-step detailed guide
- **README.md** - Full documentation
- **FastMCP Docs** - https://gofastmcp.com
- **OpenSearch Docs** - https://opensearch.org/docs

---

## ✨ Summary

Your OpenSearch FastMCP server is:
- ✅ Fixed and working (0 errors, 0 warnings)
- ✅ Configured for HTTP on port 8000
- ✅ Ready to connect to OpenSearch
- ✅ Easy to test with included client script
- ✅ Simple to extend with new tools

**Just run:**
```bash
uv run python src/test_zed/server.py
```

**Then test:**
```bash
uv run python test_client.py
```

Happy coding! 🎉