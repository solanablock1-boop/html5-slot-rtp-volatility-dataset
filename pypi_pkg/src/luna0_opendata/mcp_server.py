"""Zero-dependency stdio JSON-RPC 2.0 MCP server for LUNA0 open data.

Forwards read-only tool calls to the public Streamable HTTP MCP endpoint
(https://c.luna0.com/mcp) and optionally falls back to a local CSV dataset
via LUNA0_CATALOG_CSV for `get_game_rtp_and_mechanics`.
"""

from __future__ import annotations

import json
import os
import pathlib
import sys
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional

from . import __version__, lookup_rtp

DEFAULT_REMOTE_URL = "https://c.luna0.com/mcp"
PROTOCOL_VERSION = "2024-11-05"

TOOLS: List[Dict[str, Any]] = [
    {
        "name": "search_html5_simulators",
        "description": (
            "Search free virtual-credit HTML5 game simulators across 20 official studios "
            "with studio-reported RTP, volatility, and canonical URLs."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Game title or keyword."},
                "provider": {"type": "string", "description": "Optional studio slug (e.g. pg, pp, hacksaw)."},
                "lang": {
                    "type": "string",
                    "description": "Language code: zh-cn, zh-tw, en, pt, es, id, vi.",
                },
                "limit": {"type": "integer", "minimum": 1, "maximum": 25, "default": 8},
            },
            "required": ["query"],
        },
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    },
    {
        "name": "get_game_rtp_and_mechanics",
        "description": (
            "Return studio-reported RTP (null if unpublished), volatility, peak multiplier, "
            "and canonical free-demo URL for a numeric LUNA0 catalog game ID."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "game_id": {"type": "string", "description": "Numeric catalog ID (e.g. 5910)."},
                "lang": {"type": "string", "description": "Optional language code."},
            },
            "required": ["game_id"],
        },
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    },
    {
        "name": "list_verified_upcoming_fixtures",
        "description": (
            "List ESPN-verified upcoming sports fixtures (NBA, Premier League, NFL, "
            "Primeira Liga) with UTC kickoff times and stadiums."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "league": {
                    "type": "string",
                    "description": "League slug: nba, premier-league, epl, nfl, primeira-liga.",
                },
                "lang": {"type": "string", "description": "Language code: en or zh-cn."},
            },
            "required": ["league"],
        },
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    },
]


def _forward_remote(
    req_id: Any,
    tool_name: str,
    arguments: Dict[str, Any],
    remote_url: str,
    timeout: int = 15,
) -> Dict[str, Any]:
    payload = json.dumps(
        {
            "jsonrpc": "2.0",
            "id": req_id,
            "method": "tools/call",
            "params": {"name": tool_name, "arguments": arguments},
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        remote_url,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": f"luna0-mcp/{__version__}",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8", errors="replace").strip()
    if raw.startswith("data:") or "\ndata:" in raw:
        for line in reversed(raw.splitlines()):
            if line.startswith("data:"):
                raw = line[5:].strip()
                if raw:
                    break
    return json.loads(raw)


def handle_request(
    req: Dict[str, Any],
    remote_url: Optional[str] = None,
    csv_path: Optional[str] = None,
) -> Optional[Dict[str, Any]]:
    """Process one JSON-RPC 2.0 MCP message and return a response dict (or None for notifications)."""
    method = req.get("method")
    req_id = req.get("id")
    params = req.get("params") or {}

    if method == "notifications/initialized" or req_id is None and str(method).startswith("notifications/"):
        return None

    if method == "initialize":
        client_proto = params.get("protocolVersion") or PROTOCOL_VERSION
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": client_proto if isinstance(client_proto, str) else PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": "luna0-simulators-and-sports-mcp", "version": __version__},
            },
        }

    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}

    if method == "tools/call":
        tool_name = str(params.get("name") or "")
        arguments = params.get("arguments") or {}
        if tool_name == "get_game_rtp_and_mechanics":
            gid = str(arguments.get("game_id") or "").strip()
            if not gid.isdigit():
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [{"type": "text", "text": "Invalid game_id: expected numeric catalog ID."}],
                        "isError": True,
                    },
                }

        url = remote_url or os.environ.get("LUNA0_MCP_URL", DEFAULT_REMOTE_URL)
        local_csv = csv_path or os.environ.get("LUNA0_CATALOG_CSV")
        try:
            remote_resp = _forward_remote(req_id, tool_name, arguments, url)
            if isinstance(remote_resp, dict) and ("result" in remote_resp or "error" in remote_resp):
                remote_resp["id"] = req_id
                return remote_resp
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError):
            if tool_name == "get_game_rtp_and_mechanics" and local_csv and pathlib.Path(local_csv).is_file():
                rec = lookup_rtp(str(arguments.get("game_id", "")), local_csv)
                if rec is None:
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {
                            "content": [{"type": "text", "text": f"Game ID {arguments.get('game_id')} not found in local CSV."}],
                            "isError": True,
                        },
                    }
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(rec, ensure_ascii=False)}],
                        "isError": False,
                    },
                }
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": f"Unable to reach remote MCP endpoint: {url}"}],
                    "isError": True,
                },
            }

    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def main() -> None:
    """Run the stdio MCP JSON-RPC loop."""
    for line in sys.stdin:
        raw = line.strip()
        if not raw:
            continue
        try:
            req = json.loads(raw)
        except json.JSONDecodeError as exc:
            err = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {exc}"},
            }
            sys.stdout.write(json.dumps(err, ensure_ascii=False) + "\n")
            sys.stdout.flush()
            continue
        resp = handle_request(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
