# Fresh ATS Jobs MCP Server (Greenhouse, Lever & Ashby)

**Live B2B hiring leads for Claude Desktop, Cursor, and n8n** — Free 100 jobs/mo, Pro **$19/mo** (3,000 jobs). Public ATS boards as the data source; the RapidAPI wrapper requires an account and your own API key.

- **RapidAPI**: [Fresh ATS Jobs API](https://rapidapi.com/binbin7418/api/fresh-ats-jobs-api-greenhouse-lever-ashby-19?utm_source=github&utm_medium=mcp)
- **n8n Daily Google Sheets Template**: [08-ATS-Fresh-Jobs-to-Sheets.json](https://github.com/binbin7418-dotcom/n8n-workflows-newkwlab/blob/main/08-ATS-Fresh-Jobs-to-Sheets.json?utm_source=github&utm_medium=mcp)
- **Tutorial**: [TUTORIAL-ats-jobs-one-api-call.md](TUTORIAL-ats-jobs-one-api-call.md)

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

## Direct cURL example (small board; requires your own key)

Use the existing tutorial's Discord small-board example. It was sampled on 2026-12-30 22:52 (Asia/Shanghai) from the public Greenhouse source at 26 jobs; that is a dated source snapshot, not a current count or a guarantee of a free or successful call. Before calling, check the board's current size and your remaining balance: the free BASIC plan is 100 jobs/month, billing is by returned jobs (1 returned job = 1 unit), and the call is not free if your remaining balance is below the board's current total.

`keyword` is not currently verified as a server-side filter; filter locally and billing is by returned jobs.

```bash
curl "https://fresh-ats-jobs-api-greenhouse-lever-ashby-19.p.rapidapi.com/v1/jobs?url=https%3A%2F%2Fboards.greenhouse.io%2Fdiscord" \
  -H "x-rapidapi-host: fresh-ats-jobs-api-greenhouse-lever-ashby-19.p.rapidapi.com" \
  -H "x-rapidapi-key: YOUR_RAPIDAPI_KEY"
```
