import asyncio
import logging
from datetime import datetime

from langchain_openai import ChatOpenAI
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

logger = logging.getLogger(__name__)

DATASET = "vtm_loremaster_eval"
CONCURRENCY = 2

LLM_KWARGS = {
    "model": config.LLM_MODEL,
    "base_url": config.LLM_BASE_URL,
    "api_key": config.OPENAI_API_KEY.get_secret_value(),
    "temperature": config.LLM_TEMPERATURE,
}
EXPERIMENT_NAME = (
    f"VTM Loremaster Experiment_{config.LLM_MODEL}_temperature_{config.LLM_TEMPERATURE}_v2"
)
RUN_NAME = (
    f"run_{config.LLM_MODEL}_temperature_{config.LLM_TEMPERATURE}_v2-"
    f"{datetime.now().strftime('%y%m%d-%H%M%S')}"
)
DESCRIPTION = f"eval_{config.LLM_MODEL}_temperature_{config.LLM_TEMPERATURE}_v2"


async def main(langfuse: Langfuse) -> None:
    dataset = langfuse.get_dataset(DATASET)
    logger.info(
        "Dataset %r: %d item(s), run=%r, model=%s",
        DATASET,
        len(dataset.items),
        RUN_NAME,
        LLM_KWARGS["model"],
    )

    llm = ChatOpenAI(**LLM_KWARGS)
    judge_llm = ChatOpenAI(**JUDGE_LLM_KWARGS)
    logger.info(
        "Graph built; starting experiment (concurrency=%d, judge=%s)...",
        CONCURRENCY,
        JUDGE_LLM_KWARGS["model"],
    )
    runner = AgentRunner(build_vtm_graph(), llm)
    fact_coverage_evaluator = make_fact_coverage_evaluator(judge_llm)

    async def agent_task(*, item, **kwargs) -> str:
        preview = (item.input or "")[:80].replace("\n", " ")
        logger.info("[%s] question: %s...", item.id, preview)
        try:
            reply, trace_id = await runner.ask(
                text=item.input,
                user_id=item.id,
                session_id=f"eval-{item.id}",
            )
        except Exception:
            logger.exception("[%s] graph error", item.id)
            raise

        logger.info(
            "[%s] completed: %d chars, trace_id=%s",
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
    try:
        print(result.format())
    except UnicodeEncodeError:
        # Windows consoles (cp1252) choke on Langfuse emoji in result.format().
        import sys

        sys.stdout.buffer.write(result.format().encode("utf-8", errors="replace") + b"\n")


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
