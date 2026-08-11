from __future__ import annotations

import pytest
from langfuse import Evaluation
from langfuse.experiment import ExperimentItemResult
from src.eval.fact_coverage import (
    compute_fact_coverage_micro,
    fact_coverage_micro_run_evaluator,
    make_fact_coverage_evaluator,
    score_facts,
)
from tests.fakes import FakeLLM


@pytest.mark.asyncio
async def test_score_facts_returns_structured_result():
    llm = FakeLLM().queue_structured(
        facts=[
            {"is_present": True, "reason": "present"},
            {"is_present": False, "reason": "absent"},
        ]
    )

    result = await score_facts(
        llm,
        "answer",
        ["fact 1", "fact 2"],
    )

    assert [fact.is_present for fact in result.facts] == [True, False]
    assert result.facts[0].reason == "present"


def _item_result(*, evaluations: list[Evaluation]) -> ExperimentItemResult:
    return ExperimentItemResult(
        item={"input": "q"},
        output="a",
        evaluations=evaluations,
        trace_id=None,
        dataset_run_id=None,
    )


def test_compute_fact_coverage_micro():
    item_results = [
        _item_result(
            evaluations=[
                Evaluation(
                    name="fact_coverage",
                    value=2 / 3,
                    metadata={"fact_hits": 2, "fact_total": 3},
                )
            ]
        ),
        _item_result(
            evaluations=[
                Evaluation(
                    name="fact_coverage",
                    value=0.0,
                    metadata={"fact_hits": 0, "fact_total": 1},
                )
            ]
        ),
    ]

    total_hits, total_facts, micro = compute_fact_coverage_micro(item_results)

    assert total_hits == 2
    assert total_facts == 4
    assert micro == 0.5


@pytest.mark.asyncio
async def test_fact_coverage_evaluator_item_score():
    llm = FakeLLM().queue_structured(
        facts=[
            {"is_present": True, "reason": "ok"},
            {"is_present": True, "reason": "ok"},
            {"is_present": False, "reason": "miss"},
        ]
    )
    evaluator = make_fact_coverage_evaluator(llm)

    evaluation = await evaluator(
        input="question",
        output="answer",
        expected_output=["f1", "f2", "f3"],
        metadata={},
    )

    assert evaluation.name == "fact_coverage"
    assert evaluation.value == pytest.approx(2 / 3)
    assert evaluation.metadata["fact_hits"] == 2
    assert evaluation.metadata["fact_total"] == 3


def test_fact_coverage_micro_run_evaluator():
    item_results = [
        _item_result(
            evaluations=[
                Evaluation(
                    name="fact_coverage",
                    value=1.0,
                    metadata={"fact_hits": 3, "fact_total": 3},
                )
            ]
        ),
        _item_result(
            evaluations=[
                Evaluation(
                    name="fact_coverage",
                    value=0.0,
                    metadata={"fact_hits": 0, "fact_total": 1},
                )
            ]
        ),
    ]

    evaluation = fact_coverage_micro_run_evaluator(item_results=item_results)

    assert evaluation.name == "fact_coverage_micro"
    assert evaluation.value == pytest.approx(0.75)
    assert evaluation.comment == "3/4 facts"
