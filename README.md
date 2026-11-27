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

**LLM:** [OpenRouter](https://openrouter.ai/) is the preferred provider. The bot is
wired for an OpenAI-compatible API, but we rely on OpenRouter’s usage/cost payload
to record spend in Langfuse — other providers may work for answers, not for cost
stats.

**Observability / eval:** [Langfuse](https://langfuse.com/) is required for traces,
Telegram feedback, and dataset experiments. A free cloud project (or self-host) is
enough — create a project, copy the API keys into `LANGFUSE_*` in `.env`.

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

# Hybrid RAG baseline (rag libs + torch accelerator extra)
# GPU (CUDA 13.0):  uv sync --extra rag --extra cu130 --extra dev
# CPU-only:         uv sync --extra rag --extra cpu --extra dev
uv sync --extra rag --extra cu130 --extra dev
uv run --extra rag --extra cu130 python -m src.eval.run_rag_experiment

# Force rebuild of the persisted hybrid index (Chroma + BM25 under data/eval/rag_index/)
# PowerShell: $env:RAG_FORCE_REBUILD=1
RAG_FORCE_REBUILD=1 uv run --extra rag --extra cu130 python -m src.eval.run_rag_experiment
```

The RAG baseline is hybrid retrieval (multilingual-e5 dense + BM25 → RRF →
cross-encoder rerank) under `src/eval/rag/`. The index persists to
`data/eval/rag_index/` (gitignored). Local embedding/rerank models use CUDA
when available (`RAG_TORCH_DEVICE=auto|cuda|cpu`). Torch backend is selected via
extras (`cu130` vs `cpu`), not auto-detected by `uv sync`.

### Results (`vtm_loremaster_eval_v2`, 40 questions / 101 facts)

Evaluated with `google/gemini-3.1-flash-lite-preview` (`temperature=0.0`) as both generator and judge:

| System | Mean `fact_coverage` | Mean latency | Mean cost / answer | Report |
|---|---:|---:|---:|---|
| **Domain-routed Multi-Agent** | **0.7312** | 6.35 s | $0.0062 | [AGENT_EXPERIMENT_RESULTS.md](AGENT_EXPERIMENT_RESULTS.md) |
| **Hybrid RAG** (E5 + BM25 + RRF + rerank) | **0.6021** | 2.47 s | $0.0006 | [RAG_EXPERIMENT_RESULTS.md](RAG_EXPERIMENT_RESULTS.md) |

## Tests and pre-commit

```bash
uv sync --extra dev
uv run pytest

# install hooks (ruff, gitleaks, etc.)
uv run pre-commit install
```

## License and notices

See [NOTICE.md](NOTICE.md) for Dark Pack / World of Darkness attribution and knowledge-base reuse limits.
