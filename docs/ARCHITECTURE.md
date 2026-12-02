# Architecture

```mermaid
flowchart LR
    U[Upstream Eipgen README] -->|Weekly Sync -s ours| D[data/catalog_sources.md]
    D -->|Parsed & Hashed| C[atomistic_studio/catalog.py]
    S[atomistic_studio/sims.py] -->|8 Physics & MLIP Kernels| B[scripts/build_site.py]
    C -->|182 Records + O 1 Index| B
    P[studio/prds/benchmarks.prd.json] --> B
    B -->|Zero-Build Static SPA| G[GitHub Pages _site/]
    C & S -->|Stdio JSON-RPC / CLI| M[qas-mcp & qas --agent]
    V[evidence/verify_science.py] -->|7 Scientific Oracles| CI[GitHub Actions CI]
```

## Design Pillars

- **Single-Bundle Static UI**: Zero React/Webpack/Vite build overhead. `scripts/build_site.py` emits a self-contained `_site/` directory (`index.html`, `app.js`, `studio.css`, `catalog.json`, `catalog.csv`, `catalog.bib`, `llms.txt`, `llms-full.txt`, `atomistic-studio-offline.zip`) in under 1 second.
- **Lineage-Preserving Cloud Sync**: `scripts/sync_upstream.sh` pulls upstream `Eipgen` history into `data/catalog_sources.md` using `git merge -s ours --no-commit` + `git show` so flagship `README.md`, `studio/`, and CI configs are never overwritten.
- **Legacy Compatibility (`atlas`)**: `src/atlas/` delegates cleanly to `atomistic_studio` while keeping `python -m atlas check|build|search` and `readme_sha256` export parity intact.
- **Independent Oracle Suite**: `evidence/verify_science.py` cross-validates reduced-order simulations against `ASE`, `PySCF`, `QuTiP`, `pymatgen`, `RDKit`, `Biopython`, and `PyBaMM` on every PR.
