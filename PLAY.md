# Play & Verify in 60 Seconds

Zero-cold-start interactive checks for beginners, reviewers, GSoC 2027 mentors, and drylab scientists.

## 1. Hosted Web Workbench (Zero Install)

Open the live static studio:
<https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/>

Deep links straight into individual physics & chemistry labs:
- **Quantum Dynamics (`vibronic_mqb`)**: `?tab=sims&sim=vibronic_mqb`
- **Battery Polarization (`battery_dfn`)**: `?tab=sims&sim=battery_dfn`
- **VQE Variational Circuit (`vqe_ansatz`)**: `?tab=sims&sim=vqe_ansatz`
- **uMLIP Edge Distillation (`umlip_distill`)**: `?tab=sims&sim=umlip_distill`
- **Sabatier Catalysis (`adsorption_kinetics`)**: `?tab=sims&sim=adsorption_kinetics`

Every catalog card includes:
1. Exact upstream provenance link into [`data/catalog_sources.md`](./data/catalog_sources.md) with `#L<line>` anchor.
2. Side-by-side **Shortlist** tray (`<= 4` models) exporting verified JSON with `readme_sha256` and `source_sha256`.
3. One-click **Atlas** exports: `catalog.json`, `catalog.csv`, and `catalog.bib`.

## 2. Offline Bundle & CLI (~20 Seconds)

Build the portable bundle locally with `python scripts/build_site.py --out _site` (producing `_site/atomistic-studio-offline.zip`), download the latest artifact from [GitHub Actions](https://github.com/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry/actions), or run from source:

```bash
pip install -e ".[dev]"
ruff check .
pytest -q
qas map --agent
qas search "MACE" --limit 5 --agent
qas sim vibronic_mqb --agent
qas recommend --system excited_state --agent
python -m atlas check --agent
```

## 3. Google Colab (Zero Local Setup)

Launch [`notebooks/Atomistic_Studio_Quickstart.ipynb`](https://colab.research.google.com/github/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry/blob/main/notebooks/Atomistic_Studio_Quickstart.ipynb) to reproduce the vibronic MQB wavepacket and uMLIP distillation sweep in the browser.
