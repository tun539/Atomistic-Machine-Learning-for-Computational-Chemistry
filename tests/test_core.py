"""Core tests: catalogue taxonomy, 8 sims, MCP server, CLI, Atlas shim & notebook."""

import ast
import csv
import io
import json
import sys
from pathlib import Path

if (p := str(Path(__file__).resolve().parents[1] / "src")) not in sys.path:
    sys.path.insert(0, p)

from atlas import ROOT as ATLAS_ROOT
from atomistic_studio import catalog as cat
from atomistic_studio import cli
from atomistic_studio import mcp_server as mcp
from atomistic_studio import registry as reg
from atomistic_studio import sims

SAMPLE = "### Recently added or updated models\n- [MACE](https://github.com/ACEsuit/mace) Equivariant foundation potential for energies and forces.\n## Force Field Method\n- [=Formula](https://example.org/x) </script> test."


def test_catalog_and_notebook():
    assert ATLAS_ROOT == cat.ROOT
    r = cat.parse_catalog(SAMPLE)
    assert len(cat.select_records(r, "equivariant forces", inverted_index=cat.build_inverted_index(r))) == 1
    assert next(csv.DictReader(io.StringIO(cat.csv_text(r))))["name"] == "'=Formula"
    assert "@misc{qas_mace_" in cat.bibtex_text(r) and cat.agent_compact(r, 1)["total"] == 2
    full = cat.parse_catalog((cat.ROOT / "data" / "catalog_sources.md").read_text(encoding="utf-8"))
    assert len(full) > 150 and len(cat.taxonomy_tree(full)) == 7 and any(x["name"] == "FermiNet" for x in full)
    assert len(cat.select_records(full, section="Universal")) >= 9 and "### Force Field Method" in cat.render_readme_catalog(full, reg.LIVE_URL)
    nb = json.loads((cat.ROOT / "notebooks" / "Atomistic_Studio_Quickstart.ipynb").read_text(encoding="utf-8"))
    assert nb["nbformat"] == 4 and len(nb["cells"]) >= 2
    for c in nb["cells"]:
        if c["cell_type"] == "code":
            ast.parse("\n".join(x for x in c["source"] if not x.lstrip().startswith("!")))


def test_all_8_simulations():
    s = sims.run_all_sims()
    m = {k: v["metrics"] for k, v in s.items()}
    assert len(reg.SIM_META) == len(s) == 8 and m["umlip_distill"]["rejected_soft_mode_frames"] > 0
    assert m["vibronic_mqb"]["max_norm_error"] < 1e-11 and m["vqe_ansatz"]["vqe_error_mha"] < 1e-4
    assert m["langevin_md"]["boltzmann_l1_err"] < 0.25 and 0.05 <= sims.sim_vibronic_mqb(dephasing=0.08)["metrics"]["min_purity"] < 1.0


def test_mcp_and_cli(capsys):
    assert mcp.handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize"})["result"]["serverInfo"]["version"] == "0.2.0"
    ts = mcp.handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})["result"]["tools"]
    assert len(ts) == 6 and all(len(json.dumps(mcp.call_tool(x["name"], {"sim_id": "vqe_ansatz"} if x["name"] == "qas_run_sim" else {}))) < 3500 for x in ts)
    assert all(cli.main(c.split()) == 0 for c in ("map --agent", "taxonomy --agent", "search --section Universal --agent", "check --agent", "sim battery_dfn --agent"))
    assert "qas-repo-map/2" in capsys.readouterr().out
