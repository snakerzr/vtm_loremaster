from typing import Any
from uuid import UUID

from langfuse.langchain import CallbackHandler


def parse_openrouter_llm_output(llm_output: dict[str, Any]) -> dict[str, Any]:
    """
    Map OpenRouter token_usage → Langfuse usage_details / cost_details.

    See https://langfuse.com/docs/model-usage-and-cost
    """
    token_usage = llm_output.get("token_usage") or {}
    if not token_usage:
        return {}

    update_params: dict[str, Any] = {}
    usage_details: dict[str, int | float] = {}
    cost_details: dict[str, float] = {}
    metadata: dict[str, Any] = {}

    prompt_tokens = token_usage.get("prompt_tokens")
    completion_tokens = token_usage.get("completion_tokens")
    if prompt_tokens is not None:
        usage_details["input"] = prompt_tokens
    if completion_tokens is not None:
        usage_details["output"] = completion_tokens

    prompt_details = token_usage.get("prompt_tokens_details")
    if isinstance(prompt_details, dict):
        cached = prompt_details.get("cached_tokens")
        if cached:
            usage_details["cache_read_input_tokens"] = cached
        cache_write = prompt_details.get("cache_write_tokens")
        if cache_write:
            usage_details["input_cache_write_tokens"] = cache_write
        audio = prompt_details.get("audio_tokens")
        if audio:
            usage_details["input_audio_tokens"] = audio

    completion_details = token_usage.get("completion_tokens_details")
    if isinstance(completion_details, dict):
        reasoning = completion_details.get("reasoning_tokens")
        if reasoning:
            usage_details["reasoning_tokens"] = reasoning
        image = completion_details.get("image_tokens")
        if image:
            usage_details["output_image_tokens"] = image

    cost = token_usage.get("cost")
    raw_cost = token_usage.get("cost_details")
    if isinstance(raw_cost, dict):
        prompt_cost = raw_cost.get("upstream_inference_prompt_cost")
        completion_cost = raw_cost.get("upstream_inference_completions_cost")
        if prompt_cost is not None:
            cost_details["input"] = float(prompt_cost)
        if completion_cost is not None:
            cost_details["output"] = float(completion_cost)
        for key in (
            "upstream_inference_cache_discount",
            "cache_discount_cost",
            "cached_prompt_cost",
        ):
            cache_cost = raw_cost.get(key)
            if cache_cost is not None:
                cost_details["cache_read_input_tokens"] = float(cache_cost)
                break

    if cost is not None and cost > 0:
        cost_details["total"] = float(cost)

    if usage_details:
        update_params["usage_details"] = usage_details
    if cost_details:
        update_params["cost_details"] = cost_details

    if "cache_discount" in token_usage:
        metadata["cache_discount"] = token_usage["cache_discount"]
    if token_usage.get("is_byok") is not None:
        metadata["openrouter_is_byok"] = token_usage["is_byok"]

    for field in ("system_fingerprint", "service_tier", "id"):
        if field in llm_output:
            metadata[f"openrouter_{field}"] = llm_output[field]

    if metadata:
        update_params["metadata"] = metadata

    return update_params


class OpenRouterLangfuseCallbackHandler(CallbackHandler):
    """Langfuse CallbackHandler that ingests OpenRouter usage/cost (including cache)."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._current_response = None

    def _parse_openrouter_data(self, response: Any) -> dict[str, Any]:
        if not hasattr(response, "llm_output") or not response.llm_output:
            return {}
        llm_output = response.llm_output
        if not isinstance(llm_output, dict):
            return {}
        return parse_openrouter_llm_output(llm_output)

    def _detach_observation(self, run_id: UUID) -> Any | None:
        generation = super()._detach_observation(run_id)

        if generation and self._current_response:
            openrouter_params = self._parse_openrouter_data(self._current_response)
            if openrouter_params:
                generation.update(**openrouter_params)

        return generation

    def on_llm_end(
        self,
        response: Any,
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        **kwargs: Any,
    ) -> Any:
        self._current_response = response
        try:
            return super().on_llm_end(
                response, run_id=run_id, parent_run_id=parent_run_id, **kwargs
            )
        finally:
            self._current_response = None
