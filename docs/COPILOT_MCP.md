# AI Copilot & MCP Server (100x Token Reduction)

Traditional scientific repositories force LLMs to read multi-megabyte HTML, markdown tables, or notebook JSON (~50k–150k tokens) before answering a single question. **Atomistic & Quantum Studio** eliminates this cold start with three structured entrypoints.

## 1. Compact `AGENTS.md` + `.aiignore`

- `AGENTS.md` is strictly `< 900 B` and specifies CLI/MCP entrypoints first.
- `.aiignore` prevents coding agents from scanning `data/catalog_sources.md`, `studio/`, `notebooks/`, or build outputs unless explicitly requested.

## 2. Dense Agent CLI (`--agent`)

Every command supports `--agent` to emit minified JSON without prose:

```bash
qas map --agent
qas search "equivariant phonon" --limit 5 --agent
qas sim vqe_ansatz --agent
qas recommend --system crystal --budget minimal --agent
qas check --agent
```

## 3. Stdio MCP Server (`qas-mcp`)

Add to any MCP client (`Claude Desktop`, `Cursor`, `Antigravity`, `Windsurf`):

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

Exposed JSON-RPC 2.0 tools: `qas_repo_map`, `qas_list_sims`, `qas_run_sim`, `qas_search_catalog`, and `qas_recommend_workflow`.
