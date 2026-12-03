"""Unified CLI (`qas` / `atlas`) with `--agent` JSON."""

import argparse
import json
from pathlib import Path

from . import catalog as cat
from . import copilot as cp
from . import mcp_server as mcp
from . import registry as reg


def build_parser():
    p, src = argparse.ArgumentParser(prog="qas"), cat.ROOT / "data" / "catalog_sources.md"
    sub = p.add_subparsers(dest="cmd", required=True)
    for nm, opts in (("map", ()), ("check", ()), ("taxonomy", ()), ("search", (("query", {"nargs": "?", "default": ""}), ("--category", {}), ("--section", {}), ("--tag", {}), ("--kind", {}), ("--limit", {"type": int, "default": 12}), ("--format", {"choices": ("text", "json", "csv", "bibtex"), "default": "text"}))), ("recommend", (("--system", {"default": "crystal", "help": ",".join(cp.RULES)}), ("--query", {"default": ""}), ("--budget", {"default": "minimal"}), ("--limit", {"type": int, "default": 5}))), ("sim", (("sim_id", {"choices": [x[0] for x in reg.SIM_META]}), ("--params", {"default": "{}"}), ("--out", {"type": Path})))):
        c = sub.add_parser(nm)
        c.add_argument("--agent", action="store_true")
        if nm != "sim":
            c.add_argument("--source", type=Path, default=src)
        for fl, kw in opts:
            c.add_argument(fl, **kw)
    return p


def main(argv=None):
    """Run CLI subcommand and return POSIX exit status."""
    a = build_parser().parse_args(argv)

    def js(d):
        return cat.compact_json(d) if a.agent else json.dumps(d, indent=2)

    try:
        if a.cmd == "map":
            print(js(mcp.call_tool("qas_repo_map")))
            return 0
        if a.cmd == "sim":
            from .sims import run_sim

            pr = json.loads(a.params)
            txt = js(mcp.call_tool("qas_run_sim", {"sim_id": a.sim_id, "params": pr}) if a.agent else run_sim(a.sim_id, **pr))
            if a.out:
                a.out.parent.mkdir(parents=True, exist_ok=True)
                a.out.write_text(txt + "\n", encoding="utf-8")
            print(txt)
            return 0
        recs = cat.parse_catalog(a.source.read_text(encoding="utf-8"))
        if a.cmd == "check":
            txt = js({"records": len(recs), "mentions": sum(len(x["mentions"]) for x in recs), "ok": True}) if a.agent else f"OK: {len(recs)}"
        elif a.cmd == "taxonomy":
            t = mcp.taxonomy(recs)
            txt = cat.compact_json(t) if a.agent else "\n".join(f"{c} ({d['count']}): " + ", ".join(f"{s}={k}" for s, k in d["sections"].items()) for c, d in t["categories"].items())
        elif a.cmd == "search":
            h = cat.select_records(recs, a.query, a.category, a.tag, a.kind, cat.build_inverted_index(recs), a.section)
            s = h[: a.limit]
            txt = cat.compact_json(cat.agent_compact(h, a.limit)) if a.agent else {"csv": cat.csv_text, "bibtex": cat.bibtex_text}.get(a.format, lambda x: json.dumps(x, indent=2, ensure_ascii=False) if a.format == "json" else "\n".join(f"{r['name']} · {', '.join(r['categories'])}\n  {r['url']}" for r in x) + f"\n{len(h)} matches")(s)
        else:
            txt = js(cp.recommend_workflow(recs, cat.build_inverted_index(recs), a.system, a.query, a.budget, a.limit))
        print(txt, end="" if not a.agent and getattr(a, "format", "") in ("csv", "bibtex") else "\n")
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"qas: {exc}", flush=True)
        return 2
