# Play & Verify in 60 Seconds

Zero-cold-start interactive checks for beginners, GSoC 2027 mentors/candidates, drylab scientists, product reviewers, and AI bots.

## 1. Hosted Web Workbench (Zero Install)

Open the live static studio (`SoftwareApplication` JSON-LD enabled):
<https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/>

Deep links straight into all **8 interactive physics, quantum & electrochemistry labs**:
- **uMLIP Edge Distillation (`umlip_distill` · *npj* 2026)**: `?tab=sims&sim=umlip_distill`
- **Quantum Vibronic Dynamics (`vibronic_mqb` · *JACS* 2025)**: `?tab=sims&sim=vibronic_mqb`
- **H2 Electronic Structure (`h2_fci` · UTokyo Q25 / PySCF)**: `?tab=sims&sim=h2_fci`
- **SMM Spin Crossover (`smm_spin` · UTokyo Q25)**: `?tab=sims&sim=smm_spin`
- **Langevin BAOAB MD (`langevin_md` · OpenMM/ASE)**: `?tab=sims&sim=langevin_md`
- **VQE Variational Circuit (`vqe_ansatz` · UTokyo Q25)**: `?tab=sims&sim=vqe_ansatz`
- **Battery Polarization (`battery_dfn` · PyBaMM Chen2020)**: `?tab=sims&sim=battery_dfn`
- **Sabatier Catalysis (`adsorption_kinetics` · BEP)**: `?tab=sims&sim=adsorption_kinetics`

Every catalog card (`182` `Eipgen` `2026-10-23` models) includes:
1. Exact upstream provenance link into [`data/catalog_sources.md`](./data/catalog_sources.md) with `#L<line>` anchor.
2. Side-by-side **Shortlist** tray (`<= 4` models) exporting verified JSON with `readme_sha256` and `source_sha256`.
3. One-click **Atlas** exports: `catalog.json`, `catalog.csv`, and `catalog.bib`.

## 2. Offline Bundle, CLI & 7-Oracle CI (~20 Seconds)

Build the portable bundle locally with `python scripts/build_site.py --out _site` (emitting `_site/atomistic-studio-offline.zip`, `_site/llms.txt`, and `_site/llms-full.txt`), download the artifact from [GitHub Actions](https://github.com/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry/actions), or run from source:

```bash
pip install -e ".[dev]"
ruff check . && pytest -q && node tests/test_web.cjs
qas map --agent
qas search "MACE" --limit 5 --agent
qas sim vibronic_mqb --agent              # compact JSON for LLM agents
qas sim vibronic_mqb --out vibronic.json  # full qas-sim/2 payload for Studio upload
qas recommend --system excited_state --agent
python -m atlas check --agent

# Optional: run all 7 external scientific oracles (requires `pip install -e ".[science]"`)
python evidence/verify_science.py
```

## 3. Google Colab & Databricks Cloud Workflows

- **Google Colab (Zero Setup):** Launch [`notebooks/Atomistic_Studio_Quickstart.ipynb`](https://colab.research.google.com/github/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry/blob/main/notebooks/Atomistic_Studio_Quickstart.ipynb) to inspect taxonomy sections and run `vibronic_mqb` + `umlip_distill`.
- **Databricks Notebook / Serverless Job:**
  ```python
  %pip install -q git+https://github.com/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry.git
  import json
  from atomistic_studio.sims import run_sim
  payload = run_sim("umlip_distill", budget=10, temp_k=1050.0)  # full qas-sim/2 schema
  with open("umlip_distill.json", "w", encoding="utf-8") as f:
      json.dump(payload, f)
  ```
- **Browser Visualizer Round-Trip:** Upload any `qas-sim/2` JSON (`qas sim <id> --out sim.json` or `run_sim(...)` from Colab/Databricks, containing `id` + `chart`) into Studio's **Colab & AI** file picker (`#colab-file`) to plot curves interactively and mint a `SHA-256` evidence packet.

## 4. AI Crawlers, `qas-mcp` & Plugin Smoke Check

- **Canonical AI Bot Endpoints:** [`llms.txt`](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/llms.txt) · [`llms-full.txt`](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/llms-full.txt) · [`catalog.json`](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/catalog.json) · [`sitemap.xml`](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/sitemap.xml) · [`robots.txt`](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/robots.txt)
- **MCP Stdio Smoke Test & SDK Integration:**
  ```bash
  printf '{"jsonrpc":"2.0","id":1,"method":"tools/list"}\n' | qas-mcp
  ```
  See [`docs/COPILOT_MCP.md`](./docs/COPILOT_MCP.md) for Antigravity SDK, Gemini API/CLI, and RDKit / PubChem / Literature plugin orchestration.
