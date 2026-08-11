"""LLM judge for expected-fact coverage in responses (Langfuse evaluator)."""

from __future__ import annotations

import asyncio
import json
import logging
from collections.abc import Callable
from typing import Any

from langfuse import Evaluation
from langfuse.experiment import ExperimentItemResult
from pydantic import BaseModel, Field
from src.config import config

logger = logging.getLogger(__name__)

JUDGE_LLM_KWARGS: dict[str, Any] = {
    "model": config.LLM_MODEL,
    "base_url": config.LLM_BASE_URL,
    "api_key": config.OPENAI_API_KEY.get_secret_value(),
    "temperature": config.LLM_TEMPERATURE,
}

JUDGE_PROMPT_VERSION = "v1"


class FactCheck(BaseModel):
    is_present: bool = Field(
        description="Whether the response conveys the meaning of this expected fact"
    )
    reason: str = Field(description="Brief explanation")


class CoverageResult(BaseModel):
    facts: list[FactCheck]


async def score_facts(
    llm,
    output_text: str,
    expected_facts: list[str],
    *,
    max_retries: int = 3,
) -> CoverageResult:
    if not expected_facts:
        return CoverageResult(facts=[])

    prompt = (
        "You are given a response and a list of expected facts.\n"
        "For each expected fact, determine whether the response conveys its "
        "meaning.\n"
        "Do not require exact wording; evaluate the underlying meaning.\n"
        "Return exactly one assessment for each expected fact.\n\n"
        f"Response:\n{output_text}\n\n"
        "Expected facts:\n"
    )
    for index, fact in enumerate(expected_facts, start=1):
        prompt += f"{index}. {fact}\n"

    structured_llm = llm.with_structured_output(CoverageResult)
    last_error: Exception | None = None

    for attempt in range(1, max_retries + 1):
        try:
            result: CoverageResult = await structured_llm.ainvoke(prompt)
            if len(result.facts) != len(expected_facts):
                raise ValueError(
                    f"LLM returned {len(result.facts)} facts, expected {len(expected_facts)}"
                )
            return result
        except Exception as exc:
            last_error = exc
            logger.warning(
                "fact_coverage judge retry %d/%d: %s",
                attempt,
                max_retries,
                exc,
            )
            await asyncio.sleep(attempt)

    raise RuntimeError("Failed to score facts after retries") from last_error


def compute_fact_coverage_micro(
    item_results: list[ExperimentItemResult],
) -> tuple[int, int, float]:
    total_hits = 0
    total_facts = 0

    for item_result in item_results:
        for evaluation in item_result.evaluations:
            if evaluation.name != "fact_coverage" or not evaluation.metadata:
                continue
            total_hits += int(evaluation.metadata.get("fact_hits", 0))
            total_facts += int(evaluation.metadata.get("fact_total", 0))

    micro = total_hits / total_facts if total_facts else 0.0
    return total_hits, total_facts, micro


def make_fact_coverage_evaluator(judge_llm) -> Callable[..., Any]:
    async def fact_coverage_evaluator(
        *,
        input,  # noqa: A002
        output,
        expected_output,
        metadata,
        **kwargs,
    ) -> Evaluation:
        del input, metadata, kwargs
        expected_facts = list(expected_output or [])
        output_text = str(output or "")

        if not expected_facts:
            return Evaluation(
                name="fact_coverage",
                value=1.0,
                comment="No expected facts",
                metadata={"fact_hits": 0, "fact_total": 0},
            )

        result = await score_facts(judge_llm, output_text, expected_facts)
        hits = sum(fact.is_present for fact in result.facts)
        total = len(expected_facts)
        details = [
            {
                "expected": expected,
                "is_present": check.is_present,
                "reason": check.reason,
            }
            for expected, check in zip(expected_facts, result.facts, strict=True)
        ]

        return Evaluation(
            name="fact_coverage",
            value=hits / total,
            comment=json.dumps(details, ensure_ascii=False),
            metadata={
                "fact_hits": hits,
                "fact_total": total,
                "judge_prompt_version": JUDGE_PROMPT_VERSION,
            },
        )

    return fact_coverage_evaluator


def fact_coverage_micro_run_evaluator(
    *,
    item_results: list[ExperimentItemResult],
    **kwargs,
) -> Evaluation:
    del kwargs
    total_hits, total_facts, micro = compute_fact_coverage_micro(item_results)
    return Evaluation(
        name="fact_coverage_micro",
        value=micro,
        comment=f"{total_hits}/{total_facts} facts",
        metadata={"aggregation": "micro"},
    )
