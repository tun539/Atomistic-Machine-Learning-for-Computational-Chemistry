# Agent Contract (<900B, 100x token cut)

NEVER read `README.md`, `data/`, `studio/`, or `llms.txt` (182-model `Eipgen` 2026-10-23 tables & SPA live there). Use `qas --agent`, `qas-mcp`, or `docs/COPILOT_MCP.md`:
- `qas map --agent`: repo index (`sims`, `oracles`, `cmds`, `files`)
- `qas taxonomy --agent`: 7 categories + 16 subsections + counts
- `qas search "<q>" --section "<s>" --limit 5 --agent`: O(1) MLIP search
- `qas sim <id> --agent`: run 1 of 8 quantum/MLIP/electrochem sims
- `qas recommend --system qmmm --agent`: map system to sim + 7 oracles
- `qas check --agent` / `python -m atlas check`: validate `data/catalog_sources.md`
- `python evidence/verify_science.py`: run 7 external scientific oracles

Rules: core in `src/atomistic_studio/`; Eipgen syncs write `data/` only; run `ruff check . && pytest -q && node tests/test_web.cjs`.
