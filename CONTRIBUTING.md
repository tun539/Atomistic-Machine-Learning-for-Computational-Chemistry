# Contributing

Contributions welcome across universal MLIP curation, quantum/vibronic solvers, drylab oracle verifiers, and lightweight UI widgets.

## Architectural Rules

1. **Token & Codebase Discipline**: Keep core modules in `src/atomistic_studio/` concise, dependency-light (`numpy`, `scipy`), and free of duplicated logic. Do not bloat `studio/` with heavy frontend toolchains.
2. **Upstream Integrity**: Model sources live in [`data/catalog_sources.md`](./data/catalog_sources.md), synced automatically from `Eipgen/Atomistic-Machine-Learning-for-Computational-Chemistry` via `scripts/sync_upstream.sh`. Never edit `data/catalog_sources.md` directly for upstream entries; add custom benchmarks to `studio/prds/benchmarks.prd.json` or `src/atomistic_studio/sims.py`.
3. **Agent & Atlas Backward Compatibility**: Keep `python -m atlas build|check|search` operational and preserve `readme_sha256` in JSON exports.

## Pull Request Checklist

```bash
ruff check .
pytest -q
node --check studio/app.js
node tests/test_web.cjs
bash tests/test_sync.sh
```

Wait for all CI checks (`core-fast`, `science-verifiers`, `web-and-browser`, `markdown-link-check`) before merging.
