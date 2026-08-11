# VTM Loremaster

A Telegram bot (**Vampire Storyteller**) that answers questions about **Vampire: The Masquerade V5** rules and lore.

Instead of classic vector RAG, it uses a **domain-routed multi-agent graph** (LangGraph): a Router dispatches the question to domain experts, experts read Markdown from a file-based knowledge base, facts are written to a shared blackboard, and a Synthesizer produces the final answer.

## Stack

- Python 3.13+, [uv](https://docs.astral.sh/uv/)
- LangGraph, LangChain, OpenRouter (Gemini)
- Langfuse (traces, eval, feedback)
- aiogram 3

## Quick start

```bash
uv sync
cp .env.example .env
# fill in .env
uv run -m src.main
```

## Configuration (`.env`)

| Variable | Description |
|---|---|
| `TELEGRAM_BOT_TOKEN` | Telegram bot token |
| `OPENAI_API_KEY` | API key for an OpenAI-compatible provider (default: OpenRouter) |
| `LLM_BASE_URL` | Endpoint (default: `https://openrouter.ai/api/v1`) |
| `LLM_MODEL` | Model (default: `google/gemini-3.1-flash-lite-preview`) |
| `LLM_TEMPERATURE` | Temperature (default: `0.0`) |
| `LANGFUSE_*` | Langfuse keys and base URL |

## Layout

```
src/
  agent/       # LangGraph: Router, Experts, Synthesizer, blackboard, KB
  tg_bot/      # Telegram handlers
  telemetry/   # OpenRouter → Langfuse usage/cost
  eval/        # Langfuse experiments
data/
  knowledge_base/   # Markdown knowledge base by domain
  eval/             # Eval dataset (JSONL)
```

## Eval

```bash
# Upload the local JSONL dataset to Langfuse
uv run python -m src.eval.upload_dataset

# Run the agent-graph experiment
uv run python -m src.eval.run_experiment

# Hybrid RAG baseline (requires the rag extra)
uv sync --extra rag
uv run --extra rag python -m src.eval.run_rag_experiment

# Force rebuild of the persisted hybrid index (Chroma + BM25 under data/eval/rag_index/)
# PowerShell: $env:RAG_FORCE_REBUILD=1
RAG_FORCE_REBUILD=1 uv run --extra rag python -m src.eval.run_rag_experiment
```

The RAG baseline is hybrid retrieval (multilingual-e5 dense + BM25 → RRF →
cross-encoder rerank) under `src/eval/rag/`. The index persists to
`data/eval/rag_index/` (gitignored).

## Tests and pre-commit

```bash
uv sync --extra dev
uv run pytest

# install hooks (ruff, gitleaks, etc.)
uv run pre-commit install
```

## License and notices

See [NOTICE.md](NOTICE.md) for Dark Pack / World of Darkness attribution and knowledge-base reuse limits.
