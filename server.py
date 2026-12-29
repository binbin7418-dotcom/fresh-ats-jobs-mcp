"""Minimal stdio MCP server wrapping NewKwLab Fresh ATS Jobs API on RapidAPI."""

import json
import os
import sys
import urllib.parse
import urllib.request

HOST = "fresh-ats-jobs-api-greenhouse-lever-ashby-19.p.rapidapi.com"


def fetch_jobs(board_url: str, keyword: str = "") -> dict:
    key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not key:
        return {"error": "Set RAPIDAPI_KEY environment variable."}
    qs = urllib.parse.urlencode({k: v for k, v in {"url": board_url, "keyword": keyword}.items() if v})
    req = urllib.request.Request(f"https://{HOST}/v1/jobs?{qs}", headers={"x-rapidapi-key": key, "x-rapidapi-host": HOST})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


TOOLS = [
    {
        "name": "get_ats_jobs",
        "description": "Fetch live normalized job postings from a Greenhouse, Lever, or Ashby company board URL.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "e.g. https://boards.greenhouse.io/stripe"},
                "keyword": {"type": "string", "description": "Optional role filter, e.g. Engineer"},
            },
            "required": ["url"],
        },
    }
]


def handle_rpc(msg: dict) -> dict | None:
    mid = msg.get("id")
    method = msg.get("method")
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": mid, "result": {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "fresh-ats-jobs-mcp", "version": "1.0.0"}}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": mid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        args = (msg.get("params") or {}).get("arguments") or {}
        data = fetch_jobs(args.get("url", ""), args.get("keyword", ""))
        return {"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False, indent=2)}]}}
    if mid is not None:
        return {"jsonrpc": "2.0", "id": mid, "result": {}}
    return None


if __name__ == "__main__":
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        reply = handle_rpc(json.loads(line))
        if reply is not None:
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()
