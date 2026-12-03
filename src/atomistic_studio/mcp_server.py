"""Zero-dependency stdio JSON-RPC 2.0 MCP server."""

import json
import sys

from . import catalog as cat
from . import copilot as cp
from . import registry as reg

_CACHE = None
_S, _I = {"type": "string", "default": ""}, {"type": "integer", "default": 5}
TOOLS = [{"name": n, "description": n[4:].replace("_", " "), "inputSchema": {"type": "object", "properties": p, **({"required": r} if r else {})}} for n, p, r in (("qas_repo_map", {}, ()), ("qas_list_sims", {}, ()), ("qas_run_sim", {"sim_id": {"type": "string", "enum": [s[0] for s in reg.SIM_META]}, "params": {"type": "object"}}, ["sim_id"]), ("qas_browse_taxonomy", {}, ()), ("qas_search_catalog", {"query": _S, "section": _S, "category": _S, "limit": _I}, ()), ("qas_recommend_workflow", {"system_type": {"type": "string", "default": "crystal"}, "query": _S, "limit": _I}, ()))]


def _cat():
    global _CACHE
    if _CACHE is None:
        p = cat.ROOT / "data" / "catalog_sources.md"
        r = cat.parse_catalog(p.read_text(encoding="utf-8")) if p.is_file() else []
        _CACHE = (r, cat.build_inverted_index(r) if r else {})
    return _CACHE


def taxonomy(recs):
    return {"schema": "qas-taxonomy/1", "total": len(recs), "categories": {c["category"]: {"count": c["count"], "sections": {s["section"]: s["count"] for s in c["sections"]}} for c in cat.taxonomy_tree(recs)}}


def call_tool(name, args=None):
    """Execute an MCP tool call and return structured JSON."""
    g = (args or {}).get
    if name == "qas_repo_map":
        return reg.repo_map()
    if name == "qas_list_sims":
        return {"sims": [{"id": s[0], "title": s[1], "summary": s[2]} for s in reg.SIM_META]}
    if name == "qas_run_sim":
        from .sims import run_sim

        r = run_sim(str(g("sim_id", "umlip_distill")), **(g("params") or {}))
        return {k: r[k] for k in ("id", "kpis", "metrics", "elapsed_ms")}
    recs, idx = _cat()
    return {"qas_browse_taxonomy": lambda: taxonomy(recs), "qas_search_catalog": lambda: cat.agent_compact(cat.select_records(recs, str(g("query", "")), g("category"), g("tag"), g("kind"), idx, g("section")), int(g("limit", 5))), "qas_recommend_workflow": lambda: cp.recommend_workflow(recs, idx, str(g("system_type", "crystal")), str(g("query", "")), str(g("budget", "minimal")), int(g("limit", 5)))}[name]()


def handle_request(req):
    """Dispatch one JSON-RPC 2.0 request packet."""
    i, m, p = req.get("id"), req.get("method", ""), req.get("params") or {}
    if m == "notifications/initialized":
        return None
    try:
        res = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "atomistic-quantum-studio", "version": "0.2.0"}} if m == "initialize" else {"tools": TOOLS} if m == "tools/list" else {"content": [{"type": "text", "text": cat.compact_json(call_tool(p["name"], p.get("arguments")))}]} if m == "tools/call" else None
        return {"jsonrpc": "2.0", "id": i, **({"result": res} if res is not None else {"error": {"code": -32601, "message": f"Method not found: {m}"}})}
    except (KeyError, TypeError, ValueError, OSError) as exc:
        return {"jsonrpc": "2.0", "id": i, "error": {"code": -32602, "message": str(exc)}}


def main():
    for line in sys.stdin:
        if s := line.strip():
            try:
                resp = handle_request(json.loads(s))
            except json.JSONDecodeError as e:
                resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(e)}}
            if resp is not None:
                print(cat.compact_json(resp), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
