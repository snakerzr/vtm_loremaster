# VTM Loremaster

Telegram-бот «Вампирский Рассказчик» для ответов по правилам и лору **Vampire: The Masquerade V5**.

Вместо классического vector RAG используется **domain-routed multi-agent graph** (LangGraph): Router направляет запрос доменным экспертам, эксперты читают markdown из файловой базы знаний, факты складываются на blackboard, Synthesizer формирует финальный ответ.

## Стек

- Python 3.13+, [uv](https://docs.astral.sh/uv/)
- LangGraph, LangChain, OpenRouter (Gemini)
- Langfuse (трейсы, eval, feedback)
- aiogram 3

## Быстрый старт

```bash
uv sync
cp .env.example .env
# заполните .env
uv run -m src.main
```

## Конфигурация (`.env`)

| Переменная | Описание |
|---|---|
| `TELEGRAM_BOT_TOKEN` | Токен Telegram-бота |
| `OPENROUTER_API_KEY` | API-ключ OpenRouter |
| `LANGFUSE_*` | Ключи и URL Langfuse |
| `LLM_PROXY_MODE` | `ssh` (по умолчанию) или `direct` |
| `SSH_*` | Нужны при `LLM_PROXY_MODE=ssh` |

Для локальной разработки без SSH-туннеля:

```env
LLM_PROXY_MODE=direct
```

## Структура

```
src/
  agent/       # LangGraph: Router, Experts, Synthesizer, blackboard, KB
  tg_bot/      # Telegram handlers
  telemetry/   # OpenRouter → Langfuse usage/cost
  eval/        # Langfuse experiments
  services/    # LLM factory, SSH tunnel
data/
  knowledge_base/   # Markdown KB по доменам
  eval/             # Eval-датасет (JSONL)
```

## Eval

```bash
# Загрузить датасет в Langfuse
uv run python -m src.eval.upload_dataset

# Запустить эксперимент с агентным графом
uv run python -m src.eval.run_experiment

# RAG-бейзлайн (нужен extra rag)
uv sync --extra rag
uv run --extra rag python -m src.eval.run_rag_experiment
```

## Тесты и pre-commit

```bash
uv sync --extra dev
uv run pytest

# установить хуки (ruff, gitleaks и пр.)
uv run pre-commit install
```

## Архитектура

```mermaid
flowchart TD
    TG[Telegram] --> Runner[AgentRunner]
    Runner --> Graph[LangGraph]
    Graph --> Router
    Router --> Experts
    Experts -->|read_document| KB[data/knowledge_base]
    Experts --> Blackboard
    Router --> Synthesizer
    Synthesizer --> Runner
```
