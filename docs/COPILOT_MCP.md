# AI Copilot, MCP Server, Bots & Cloud Workflows (100x Token Reduction)

This repository separates **web crawler discovery** from **coding-agent context**:
- **AI Search / Web Crawlers:** Read [`README.md`](../README.md), [`llms.txt`](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/llms.txt), [`llms-full.txt`](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/llms-full.txt), [`catalog.json`](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/catalog.json), [`sitemap.xml`](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/sitemap.xml), and the `SoftwareApplication` JSON-LD in [`studio/index.html`](../studio/index.html).
- **Local Coding Agents (`< 900 B`):** Read only [`AGENTS.md`](../AGENTS.md) (`.aiignore` skips `README.md`, `data/`, `studio/`, `notebooks/`, `llms.txt`) and call `qas --agent` or `qas-mcp`.

## 1. Dense Agent CLI (`qas --agent` vs Browser `--out`)

```bash
qas map --agent
qas taxonomy --agent
qas search "equivariant" --section "Universal" --limit 5 --agent
qas recommend --system qmmm --budget minimal --agent
qas sim vqe_ansatz --agent               # compact: {id, kpis, metrics, elapsed_ms}
qas sim vqe_ansatz --out vqe.json        # full qas-sim/2 JSON for Studio #colab-file upload
qas check --agent
```

- **8 Valid `sim_id` Values:** `umlip_distill`, `vibronic_mqb`, `h2_fci`, `smm_spin`, `langevin_md`, `vqe_ansatz`, `battery_dfn`, `adsorption_kinetics`.
- **Valid `--system` Keys (`recommend`):** `crystal`, `molecule`, `excited_state`, `vibronic`, `spin_magnet`, `magnetism`, `battery`, `electrolyte`, `catalysis`, `qmmm`, `qm/mm`, `universal`, `graph`, `transformer`, `kernel`, `non_graph`, `tools`, `dft`, `quantum_chemistry`, `wavefunction`, `green_function`, `qmc`, `sqm`, `semi_empirical`, `no_sqm`, `coarse_grained`, `enhanced_sampling`, `recent`.

## 2. Stdio MCP Server (`qas-mcp`)

Add to Claude Desktop, Cursor, Windsurf, or Antigravity:

```json
{
  "mcpServers": {
    "atomistic-studio": {
      "command": "qas-mcp",
      "args": []
    }
  }
}
```

| JSON-RPC 2.0 Tool | Input Arguments | Output |
| :--- | :--- | :--- |
| `qas_repo_map` | `{}` | Schema `qas-repo-map/2` (`sims`, `oracles`, `cmds`, `files`) |
| `qas_list_sims` | `{}` | All 8 `sim_id`, `title`, and `summary` records |
| `qas_run_sim` | `{"sim_id": "<id>", "params": {}}` | Compact `{id, kpis, metrics, elapsed_ms}` |
| `qas_browse_taxonomy` | `{}` | 7 categories + 16 subsections with counts |
| `qas_search_catalog` | `{"query": "", "section": "", "category": "", "limit": 5}` | `O(1)` indexed catalog hits (`total`, `items`) |
| `qas_recommend_workflow` | `{"system_type": "crystal", "query": "", "limit": 5}` | Recommended sim + oracles + top models |

## 3. Google Antigravity SDK, Gemini API & Scientific Plugins

- **Google Antigravity SDK (`google-antigravity`):** Attach `qas-mcp` as an MCP stdio tool provider on `LocalAgentConfig` so agents invoke `qas_browse_taxonomy`, `qas_search_catalog`, `qas_recommend_workflow`, and `qas_run_sim` without scraping Markdown.
- **Gemini API / CLI:** Ground prompts with [`llms.txt`](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/llms.txt) or pipe compact CLI outputs (`qas taxonomy --agent`, `qas recommend --system ... --agent`) into structured context.
- **RDKit, PubChem & Literature Drylab Ecosystem:** Combine `qas-mcp` alongside cheminformatics and literature MCP/SDK plugins:
  1. Resolve molecules/CIDs/SMILES via **PubChem** and generate/validate 3D conformers via **RDKit** (`ETKDGv3` parity already checked in [`evidence/verify_science.py`](../evidence/verify_science.py)).
  2. Ground primary papers via **arXiv / Europe PMC** literature plugins (*npj* 2026 `s41524-026-02023-y`, *JACS* 2025 `10.1021/jacs.5c03336`, UTokyo Q25) and query matching 182-model potentials via `qas_search_catalog`.
  3. Run fast parameter sweeps with `qas_run_sim`, then cross-validate against the 7 CI oracles (`ASE`, `PySCF`, `QuTiP`, `pymatgen`, `RDKit`, `Biopython`, `PyBaMM`).

## 4. Databricks & Google Colab Cloud Workflows

- **Google Colab:** Open [`notebooks/Atomistic_Studio_Quickstart.ipynb`](../notebooks/Atomistic_Studio_Quickstart.ipynb) (`vibronic_mqb` + `umlip_distill` + taxonomy count check).
- **Databricks Notebooks / Serverless Jobs:** Install once in a notebook cell (`%pip install -q git+https://github.com/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry.git`), then call `atomistic_studio.catalog` (`parse_catalog`, `select_records`, `taxonomy_tree`) and `atomistic_studio.sims` (`run_sim`, `run_all_sims`).
- **Visual Studio Import:** Persist `run_sim("<id>", ...)` (`qas-sim/2` JSON with `id` + `chart`) to DBFS/Unity Catalog Volumes or local disk and load it via `#colab-file` in the live Studio to inspect curves and save `SHA-256` evidence packets.
