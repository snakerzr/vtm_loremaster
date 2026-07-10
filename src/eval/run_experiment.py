import asyncio
import logging
from datetime import datetime

from langfuse import Langfuse
from src.agent import AgentRunner, build_vtm_graph
from src.config import config
from src.eval.fact_coverage import (
    JUDGE_LLM_KWARGS,
    JUDGE_PROMPT_VERSION,
    fact_coverage_micro_run_evaluator,
    make_fact_coverage_evaluator,
)
from src.logging_setup import setup_logging
from src.services.llm_factory import get_llm_client

logger = logging.getLogger(__name__)

DATASET = "vtm_loremaster_eval_v2"
CONCURRENCY = 2

LLM_KWARGS = {
    "model": "google/gemini-3.1-flash-lite-preview",
    "base_url": "https://openrouter.ai/api/v1",
    "api_key": config.OPENROUTER_API_KEY.get_secret_value(),
    "temperature": 0.0,
}
EXPERIMENT_NAME = "VTM Loremaster Experiment_gemini-3.1-flash-lite-preview_temperature_0_v2"
RUN_NAME = (
    f"run_gemini-3.1-flash-lite-preview_temperature_0_v2-{datetime.now().strftime('%y%m%d-%H%M%S')}"
)
DESCRIPTION = "eval_gemini-3.1-flash-lite-preview_temperature_0_v2"


def _is_event_loop_closed_error(exc: BaseException) -> bool:
    return isinstance(exc, RuntimeError) and "Event loop is closed" in str(exc)


async def main(langfuse: Langfuse) -> None:
    result = None
    dataset = langfuse.get_dataset(DATASET)
    logger.info(
        "Датасет %r: %d item(s), run=%r, model=%s",
        DATASET,
        len(dataset.items),
        RUN_NAME,
        LLM_KWARGS["model"],
    )

    try:
        async with (
            get_llm_client(**LLM_KWARGS) as llm,
            get_llm_client(**JUDGE_LLM_KWARGS) as judge_llm,
        ):
            logger.info(
                "Граф собран, запуск эксперимента (concurrency=%d, judge=%s)...",
                CONCURRENCY,
                JUDGE_LLM_KWARGS["model"],
            )
            runner = AgentRunner(build_vtm_graph(), llm)
            fact_coverage_evaluator = make_fact_coverage_evaluator(judge_llm)

            async def agent_task(*, item, **kwargs) -> str:
                preview = (item.input or "")[:80].replace("\n", " ")
                logger.info("[%s] вопрос: %s...", item.id, preview)
                try:
                    reply, trace_id = await runner.ask(
                        text=item.input,
                        user_id=item.id,
                        session_id=f"eval-{item.id}",
                    )
                except Exception:
                    logger.exception("[%s] ошибка графа", item.id)
                    raise

                logger.info(
                    "[%s] готово: %d симв., trace_id=%s",
                    item.id,
                    len(reply),
                    trace_id or "—",
                )
                return reply

            result = dataset.run_experiment(
                name=EXPERIMENT_NAME,
                run_name=RUN_NAME,
                description=DESCRIPTION,
                task=agent_task,
                evaluators=[fact_coverage_evaluator],
                composite_evaluator=None,
                run_evaluators=[fact_coverage_micro_run_evaluator],
                max_concurrency=CONCURRENCY,
                metadata={
                    "model": llm.model_name,
                    "judge_model": JUDGE_LLM_KWARGS["model"],
                    "judge_temperature": JUDGE_LLM_KWARGS["temperature"],
                    "judge_prompt_version": JUDGE_PROMPT_VERSION,
                },
            )
    except RuntimeError as exc:
        if not _is_event_loop_closed_error(exc):
            raise
        logger.warning("Игнорируем ошибку cleanup httpx после эксперимента: %s", exc)

    if result is not None:
        print(result.format())


if __name__ == "__main__":
    setup_logging()
    logger.info("Starting experiment...")
    langfuse = Langfuse(
        public_key=config.LANGFUSE_PUBLIC_KEY.get_secret_value(),
        secret_key=config.LANGFUSE_SECRET_KEY.get_secret_value(),
        base_url=config.LANGFUSE_BASE_URL.strip(),
        timeout=100,
    )
    try:
        asyncio.run(main(langfuse))
    finally:
        langfuse.shutdown()
    logger.info("Experiment completed.")
