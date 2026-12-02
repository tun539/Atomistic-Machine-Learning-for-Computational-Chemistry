"""Core tests: catalogue, 8 sims, MCP server, CLI, Atlas shim, and Colab notebook."""

from __future__ import annotations

import ast
import csv
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from atlas import ROOT as ATLAS_ROOT
from atomistic_studio.catalog import ROOT as PKG_ROOT
from atomistic_studio.catalog import (
    agent_compact,
    bibtex_text,
    build_inverted_index,
    csv_text,
    parse_catalog,
    select_records,
)
from atomistic_studio.cli import main as cli_main
from atomistic_studio.mcp_server import call_tool, handle_request
from atomistic_studio.registry import SIM_META
from atomistic_studio.sims import run_all_sims, sim_vibronic_mqb

SAMPLE = """### Recently added or updated models
- [MACE](https://github.com/ACEsuit/mace) Equivariant foundation potential for energies and forces.
## Force Field Method
- [=Formula](https://example.org/x) </script> test."""


def test_catalog_and_notebook():
    assert ATLAS_ROOT == PKG_ROOT
    recs = parse_catalog(SAMPLE)
    idx = build_inverted_index(recs)
    assert len(select_records(recs, "equivariant forces", inverted_index=idx)) == 1
    assert next(csv.DictReader(io.StringIO(csv_text(recs))))["name"] == "'=Formula"
    assert "@misc{qas_mace_" in bibtex_text(recs)
    assert agent_compact(recs, 1)["total"] == 2
    full = parse_catalog((PKG_ROOT / "data" / "catalog_sources.md").read_text(encoding="utf-8"))
    assert len(full) > 150
    nb = json.loads((PKG_ROOT / "notebooks" / "Atomistic_Studio_Quickstart.ipynb").read_text(encoding="utf-8"))
    assert nb["nbformat"] == 4 and len(nb["cells"]) >= 2
    for cell in nb["cells"]:
        if cell["cell_type"] == "code":
            code = "\n".join(line for line in cell["source"] if not line.lstrip().startswith("!"))
            ast.parse(code)


def test_all_8_simulations():
    assert len(SIM_META) == 8
    all_s = run_all_sims()
    assert len(all_s) == 8 and all_s["umlip_distill"]["metrics"]["rejected_soft_mode_frames"] > 0
    assert all_s["vibronic_mqb"]["metrics"]["max_norm_error"] < 1e-11
    assert all_s["vqe_ansatz"]["metrics"]["vqe_error_mha"] < 1e-4
    assert all_s["langevin_md"]["metrics"]["boltzmann_l1_err"] < 0.25
    assert 0.05 <= sim_vibronic_mqb(dephasing=0.08)["metrics"]["min_purity"] < 1.0


def test_mcp_and_cli(capsys):
    assert handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize"})["result"]["serverInfo"]["version"] == "0.2.0"
    tools = handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})["result"]["tools"]
    assert len(tools) == 5
    for t in tools:
        assert len(json.dumps(call_tool(t["name"], {"sim_id": "vqe_ansatz"} if t["name"] == "qas_run_sim" else {}))) < 3000
    assert cli_main(["map", "--agent"]) == 0 and cli_main(["check", "--agent"]) == 0 and cli_main(["sim", "battery_dfn", "--agent"]) == 0
    assert "qas-repo-map/2" in capsys.readouterr().out
