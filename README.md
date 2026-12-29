# Fresh ATS Jobs MCP Server (Greenhouse, Lever & Ashby)

**Live B2B hiring leads for Claude Desktop, Cursor, and n8n** — Free 100 jobs/mo, Pro **$19/mo** (3,000 jobs), zero login walls.

- **RapidAPI**: [Fresh ATS Jobs API](https://rapidapi.com/binbin7418/api/fresh-ats-jobs-api-greenhouse-lever-ashby-19?utm_source=github&utm_medium=mcp)
- **n8n Daily Google Sheets Template**: [08-ATS-Fresh-Jobs-to-Sheets.json](https://github.com/binbin7418-dotcom/n8n-workflows-newkwlab/blob/main/08-ATS-Fresh-Jobs-to-Sheets.json?utm_source=github&utm_medium=mcp)

## 3-Minute Quickstart (Claude Desktop / Cursor)

```bash
export RAPIDAPI_KEY="YOUR_RAPIDAPI_KEY"
```

Add to `claude_desktop_config.json` or `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "fresh-ats-jobs": {
      "command": "python",
      "args": ["/absolute/path/to/fresh-ats-jobs-mcp/server.py"],
      "env": {
        "RAPIDAPI_KEY": "YOUR_RAPIDAPI_KEY"
      }
    }
  }
}
```

## Direct cURL Test

```bash
curl -s "https://fresh-ats-jobs-api-greenhouse-lever-ashby-19.p.rapidapi.com/v1/jobs?url=https%3A%2F%2Fboards.greenhouse.io%2Fstripe&keyword=Engineer" \
  -H "x-rapidapi-key: $RAPIDAPI_KEY" \
  -H "x-rapidapi-host: fresh-ats-jobs-api-greenhouse-lever-ashby-19.p.rapidapi.com"
```
