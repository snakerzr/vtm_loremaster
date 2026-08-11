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
| `OPENAI_API_KEY` | API-ключ OpenAI-совместимого провайдера (по умолчанию OpenRouter) |
| `LLM_BASE_URL` | Endpoint (дефолт: `https://openrouter.ai/api/v1`) |
| `LLM_MODEL` | Модель (дефолт: `google/gemini-3.1-flash-lite-preview`) |
| `LLM_TEMPERATURE` | Temperature (дефолт: `0.0`) |
| `LANGFUSE_*` | Ключи и URL Langfuse |

## Структура

```
src/
  agent/       # LangGraph: Router, Experts, Synthesizer, blackboard, KB
  tg_bot/      # Telegram handlers
  telemetry/   # OpenRouter → Langfuse usage/cost
  eval/        # Langfuse experiments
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
