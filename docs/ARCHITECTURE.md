# Architecture

```mermaid
flowchart LR
    U["Upstream Eipgen README (2026-10-23)"] -->|Weekly Sync -s ours| D["data/catalog_sources.md"]
    D -->|Parsed & Hashed| C["atomistic_studio/catalog.py"]
    S["atomistic_studio/sims.py"] -->|8 Physics & MLIP Kernels| B["scripts/build_site.py"]
    C -->|"182 Records + O(1) Index"| B
    P["studio/prds/benchmarks.prd.json"] --> B
    B -->|"Static SPA + JSON-LD + llms.txt + ZIP"| G["GitHub Pages _site/ & AI Crawlers"]
    C & S -->|"Stdio JSON-RPC / CLI (<900B)"| M["qas-mcp & qas --agent (Antigravity / Gemini + Plugins)"]
    C & S -->|"pip install git+..."| N["Colab & Databricks"]
    V["evidence/verify_science.py"] -->|7 Scientific Oracles| CI["GitHub Actions CI"]
```

## Design Pillars

- **Single-Bundle Static UI & GEO Surface:** Zero React/Webpack/Vite build overhead. [`scripts/build_site.py`](../scripts/build_site.py) compiles a self-contained `_site/` directory (`index.html` with `SoftwareApplication` JSON-LD from [`studio/index.html`](../studio/index.html), `app.js`, `studio.css`, `catalog.json`, `catalog.csv`, `catalog.bib`, `llms.txt`, `llms-full.txt`, `robots.txt`, `sitemap.xml`, `build-info.json`, `atomistic-studio-offline.zip`) in under 1 second.
- **Two-Tier AI Access Boundary:** Web crawlers and search bots read [`README.md`](../README.md), `llms.txt`, `llms-full.txt`, `catalog.json`, and JSON-LD; coding agents stay under `<900 B` via [`AGENTS.md`](../AGENTS.md) + [`.aiignore`](../.aiignore) and query `qas --agent` / `qas-mcp` (compatible with Antigravity SDK, Gemini API/CLI, and RDKit/PubChem/Literature plugins).
- **4-Anchor Simulation Unification:** [`src/atomistic_studio/registry.py`](../src/atomistic_studio/registry.py) maps `Eipgen` (`2026-10-23`) taxonomy subsections directly to the 8 solvers in [`src/atomistic_studio/sims.py`](../src/atomistic_studio/sims.py) (*npj* 2026 `umlip_distill`, *JACS* 2025 `vibronic_mqb`, UTokyo Q25 `vqe_ansatz`/`h2_fci`/`smm_spin`, PyBaMM `battery_dfn`, `langevin_md`, `adsorption_kinetics`) using only `numpy` + `scipy` at core runtime (Colab/Databricks friendly).
- **Lineage-Preserving Cloud Sync:** [`scripts/sync_upstream.sh`](../scripts/sync_upstream.sh) pulls upstream `Eipgen` history into [`data/catalog_sources.md`](../data/catalog_sources.md) using `git merge -s ours --no-commit` + `git show` so [`README.md`](../README.md), `studio/`, `docs/`, and CI configs are never overwritten.
- **Legacy Compatibility (`atlas`):** `src/atlas/` delegates cleanly to `atomistic_studio` while keeping `python -m atlas check|build|search` and `readme_sha256` export parity intact.
- **Independent 7-Oracle Suite:** [`evidence/verify_science.py`](../evidence/verify_science.py) cross-validates reduced-order simulations against `ASE`, `PySCF`, `QuTiP`, `pymatgen`, `RDKit`, `Biopython`, and `PyBaMM` on every PR.
