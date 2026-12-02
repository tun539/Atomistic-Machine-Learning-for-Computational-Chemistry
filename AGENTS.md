# Agent Contract (<900B, 100x token cut)

Use `qas` `--agent` CLI or `qas-mcp` instead of reading `data/` or `studio/`:
- `qas map --agent`: dense JSON index (`sims`, `cmds`, `files`)
- `qas search "<query>" --limit 5 --agent`: O(1) search over 182 MLIPs
- `qas sim <id> --agent`: run 1 of 8 physics/chemistry/quantum simulations
- `qas recommend --system crystal --agent`: recommend workflows & potentials
- `qas check --agent` / `python -m atlas check`: validate `data/catalog_sources.md`
- `python evidence/verify_science.py`: run 7 external scientific oracles

Rules:
- Core logic lives in `src/atomistic_studio/` (`cli.py`, `catalog.py`, `sims.py`, `mcp_server.py`, `copilot.py`).
- Upstream `Eipgen` pulls ONLY update `data/catalog_sources.md`; never overwrite `README.md`.
- Run `ruff check . && pytest -q` before pushing.
