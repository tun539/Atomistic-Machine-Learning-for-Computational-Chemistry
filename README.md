<p align="center">
  <img src="./docs/assets/studio-banner.svg" alt="Atomistic & Quantum Studio Hero Banner" width="100%" />
</p>

<div align="center">

[![Live Studio](https://img.shields.io/badge/LIVE_STUDIO-Launch_in_Browser-0ea5e9?style=for-the-badge&logo=googlechrome&logoColor=white)](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/)
[![Colab Quickstart](https://img.shields.io/badge/COLAB-60s_Quickstart-f97316?style=for-the-badge&logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry/blob/main/notebooks/Atomistic_Studio_Quickstart.ipynb)
[![Offline Bundle](https://img.shields.io/badge/OFFLINE-Static_SPA_%2B_ZIP-10b981?style=for-the-badge)](./PLAY.md)
[![CI Status](https://img.shields.io/github/actions/workflow/status/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry/ci-deploy.yml?branch=main&style=for-the-badge&label=7-ORACLE_CI)](https://github.com/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry/actions/workflows/ci-deploy.yml)
[![MCP Ready](https://img.shields.io/badge/AI_%2F_MCP-100x_Token_Cut-6366f1?style=for-the-badge)](./docs/COPILOT_MCP.md)
[![License: MIT](https://img.shields.io/badge/LICENSE-MIT-334155?style=for-the-badge)](./LICENSE)

**Zero-Cold-Start Workbench for Machine-Learned Interatomic Potentials (`182` Curated Models), Vibronic Quantum Dynamics (`8` Live Labs), and Independent Drylab Verification (`7` Scientific Oracles).**

[Launch Live Workbench](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/) · [60-Second Playbook](./PLAY.md) · [Architecture](./docs/ARCHITECTURE.md) · [AI & MCP Guide](./docs/COPILOT_MCP.md) · [Upstream Eipgen Archive](./data/catalog_sources.md)

</div>

---

## Why Atomistic & Quantum Studio?

Computational chemistry, universal MLIP benchmarking (`Eipgen` catalog), and quantum dynamics tools typically suffer from heavy multi-GB environments, high documentation sprawl for LLMs, and brittle hand-maintained forks. This studio preserves **100% of the upstream catalog and `atlas` compatibility** while re-engineering the stack for **GSoC 2027 contributors, drylabs, startup demos, and AI coding agents**:

| Engineering Pillar | Legacy Fork Baseline | Rebuilt Studio Design | Practical Benefit |
| :--- | :--- | :--- | :--- |
| **AI Agent Cold-Start** | Raw `README.md` + HTML prose | [`AGENTS.md`](./AGENTS.md) (`<900 B`) + [`qas-mcp`](./docs/COPILOT_MCP.md) + `--agent` JSON | **~100x fewer LLM tokens** per task |
| **Runtime & Search Speed** | Unindexed client table scan | Inverted token index (`O(1)` lookup) + vectorized NumPy/SciPy | **Sub-ms search**, rapid zero-bundler SPA |
| **8 Interactive Labs** | Catalog viewer only | **8 live simulations** (`vibronic_mqb`, `vqe_ansatz`, `umlip_distill`, `battery_dfn`, etc.) | Explore physics/chemistry in browser or CLI |
| **7 Scientific Oracles** | Single ASE smoke test | [`verify_science.py`](./evidence/verify_science.py) cross-checked against 7 engines | Zero silent physics regressions on PRs |
| **Lineage-Safe Upstream Sync** | Upstream merges overwrite custom UI | [`sync_upstream.sh`](./scripts/sync_upstream.sh) merges `-s ours` -> [`data/catalog_sources.md`](./data/catalog_sources.md) | Automated Eipgen updates without clobbering UI |

---

## System Workflow & Verification Pipeline

```mermaid
flowchart LR
    U[Upstream Eipgen Catalog] -->|Weekly -s ours Sync| D[data/catalog_sources.md]
    D -->|Line-Anchored Index + SHA256| C[atomistic_studio.catalog]
    K[8 Physics & MLIP Kernels] --> B[scripts/build_site.py]
    C -->|182 Curated Records| B
    B -->|Zero-Build SPA + GEO + Offline ZIP| P[GitHub Pages Live Studio]
    C & K -->|Stdio JSON-RPC & --agent| A[qas-mcp / AI Agents]
    V[7 Scientific Oracles in CI] --> P
```

---

## 8 Live Simulation Labs (Browser · CLI · Colab)

Click any deep link below to launch the parameter-tunable solver in the hosted Studio, or invoke via `qas sim <id> --agent`:

| ID | Lab Domain | Core Physics / ML Method | Direct Live Link |
| :--- | :--- | :--- | :--- |
| `umlip_distill` | Universal Potentials | HT-MD + MSD soft-mode guard + D-optimal active learning | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=umlip_distill) |
| `vibronic_mqb` | Photochemistry | Non-adiabatic conical intersection (`expm` + Lindblad) | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=vibronic_mqb) |
| `vqe_ansatz` | Quantum Computing | Parameterized 2-qubit VQE convergence toward FCI | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=vqe_ansatz) |
| `h2_fci` | Electronic Structure | Contracted STO-3G H2 dissociation curve (RHF vs FCI) | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=h2_fci) |
| `smm_spin` | Molecular Magnetism | Single-molecule magnet Zeeman crossover & entanglement | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=smm_spin) |
| `langevin_md` | Statistical Mechanics | BAOAB Langevin integration over double-well potential | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=langevin_md) |
| `battery_dfn` | Electrochemistry | Single-particle vs Doyle-Fuller-Newman C-rate gap | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=battery_dfn) |
| `adsorption_kinetics` | Heterogeneous Catalysis | Sabatier BEP volcano & microkinetic turnover rate | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=adsorption_kinetics) |

---

## 7 Independent Scientific Oracles (Automated CI)

Every commit and pull request runs [`evidence/verify_science.py`](./evidence/verify_science.py) against external domain libraries:

| Oracle Engine | Verified System | Pass Criterion |
| :--- | :--- | :--- |
| **ASE (`3.30+`)** | Cu FCC (`EMT`) & Ar2 dimer (`LennardJones`) | Force vs finite-difference parity `< 1e-5 eV/A` |
| **PySCF (`RHF`/`FCI`)** | H2 STO-3G at `0.5, 0.74, 1.5, 2.5 A` + VQE | Analytic & FCI residual `< 2e-7 Eh` |
| **QuTiP (`mesolve`)** | Conical intersection open-system Lindblad | State population $L_\infty$ parity `< 2e-3` |
| **pymatgen** | Cu `Fm-3m` & SrTiO3 `Pm-3m` crystals | Spacegroup symmetry & `CN = 12` exact |
| **RDKit (`ETKDGv3`)** | 4 drug & photochromic 3D conformers | 3D embedding + valence constraints (`4/4` pass) |
| **Biopython** | Ubiquitin-motif peptide ProtParam & N-CA bond | Bond geometry parity (`1.458 A`) & MW check |
| **PyBaMM (`Chen2020`)** | 2C vs 0.2C SPM/DFN cell overpotential gap | High-rate vs low-rate gap `> 2.5x` |

---

## 30-Second Quickstart & Legacy `atlas` Parity

```bash
# Install editable package + lint/test dependencies
pip install -e ".[dev]"

# Zero-prose AI / CI commands
qas map --agent
qas search "MACE equiv" --limit 5 --agent
qas sim vibronic_mqb --agent

# Full legacy `atlas` CLI compatibility (exports include readme_sha256)
python -m atlas build --out _site
python -m atlas check
python -m atlas search "MACE"
```

Read [`PLAY.md`](./PLAY.md) for browser interactive checks, Chrome CDP end-to-end verification, and offline bundle downloads.

---

## Upstream Attribution & Scientific Inspirations

This repository stands on the shoulders of:
1. [`Eipgen/Atomistic-Machine-Learning-for-Computational-Chemistry`](https://github.com/Eipgen/Atomistic-Machine-Learning-for-Computational-Chemistry) — upstream curated catalog of 182 descriptors, interatomic potentials, and datasets, continuously synced into [`data/catalog_sources.md`](./data/catalog_sources.md).
2. [UTokyo UCI Project 00025](https://www.u-tokyo.ac.jp/adm/uci/en/projects/quantum/project_00025.html) — quantum chemical accuracy benchmarks inspiring `vqe_ansatz` and `h2_fci`.
3. [Driven Chemical Quantum Dynamics (Phys.org / JACS 2025)](https://phys.org/news/2025-05-quantum-simulation-captures-driven-chemical.html) — laser-driven non-adiabatic dynamics inspiring `vibronic_mqb`.
4. [Distilled Universal Potentials (*npj Computational Materials* 2026)](https://www.nature.com/articles/s41524-026-02023-y) — hardware-efficient uMLIP distillation inspiring `umlip_distill`.

Details on how each source maps to solver mathematics are cataloged in [`docs/LANDSCAPE.md`](./docs/LANDSCAPE.md).
