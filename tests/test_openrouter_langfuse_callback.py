from types import SimpleNamespace

from src.telemetry.openrouter_langfuse_callback import (
    OpenRouterLangfuseCallbackHandler,
    parse_openrouter_llm_output,
)


def test_parse_usage_and_cost_with_cache():
    llm_output = {
        "token_usage": {
            "prompt_tokens": 1000,
            "completion_tokens": 200,
            "total_tokens": 1200,
            "prompt_tokens_details": {"cached_tokens": 400, "cache_write_tokens": 50},
            "completion_tokens_details": {"reasoning_tokens": 30},
            "cost": 0.012,
            "cost_details": {
                "upstream_inference_prompt_cost": 0.008,
                "upstream_inference_completions_cost": 0.004,
            },
        },
        "id": "gen-abc",
    }

    params = parse_openrouter_llm_output(llm_output)

    assert params["usage_details"] == {
        "input": 1000,
        "output": 200,
        "cache_read_input_tokens": 400,
        "input_cache_write_tokens": 50,
        "reasoning_tokens": 30,
    }
    assert params["cost_details"] == {
        "input": 0.008,
        "output": 0.004,
        "total": 0.012,
    }
    assert params["metadata"]["openrouter_id"] == "gen-abc"


def test_parse_cost_only():
    params = parse_openrouter_llm_output({"token_usage": {"cost": 0.5, "cost_details": {}}})
    assert params == {"cost_details": {"total": 0.5}}


def test_parse_empty():
    assert parse_openrouter_llm_output({}) == {}
    assert parse_openrouter_llm_output({"token_usage": {}}) == {}


def test_handler_uses_llm_output():
    response = SimpleNamespace(
        llm_output={
            "token_usage": {
                "prompt_tokens": 10,
                "completion_tokens": 5,
                "cost": 0.001,
                "cost_details": {
                    "upstream_inference_prompt_cost": 0.0006,
                    "upstream_inference_completions_cost": 0.0004,
                },
            }
        }
    )
    handler = OpenRouterLangfuseCallbackHandler()
    parsed = handler._parse_openrouter_data(response)
    assert parsed["usage_details"]["input"] == 10
    assert parsed["cost_details"]["total"] == 0.001
