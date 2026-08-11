from langgraph.graph import END, StateGraph
from langgraph.types import RetryPolicy, default_retry_on
from pydantic import ValidationError
from src.agent.expert_loader import load_experts
from src.agent.knowledge_base import DEFAULT_KB_DIR
from src.agent.nodes.expert import create_expert_node
from src.agent.nodes.router import create_router_node
from src.agent.nodes.synthesizer import synthesizer_node
from src.agent.state import VTMState

MAX_ITERATIONS = 8


def _llm_node_retry_on(exc: Exception) -> bool:
    if isinstance(exc, ValidationError):
        return True

    return default_retry_on(exc)


LLM_NODE_RETRY = RetryPolicy(
    initial_interval=1.0,
    backoff_factor=2.0,
    max_interval=60.0,
    max_attempts=3,
    jitter=True,
    retry_on=_llm_node_retry_on,
)


def make_route_to_next(expert_ids: list[str]):
    """Conditional edge after the Router: valid experts or Synthesizer."""

    def route_to_next(state: VTMState):
        next_agents = state.get("next_agents", [])

        if not next_agents:
            return "Synthesizer"

        if state.get("iteration_count", 0) >= MAX_ITERATIONS:
            return "Synthesizer"

        valid_experts = [e for e in next_agents if e in expert_ids]
        return valid_experts if valid_experts else "Synthesizer"

    return route_to_next


def build_vtm_graph(knowledge_base_dir: str = DEFAULT_KB_DIR):
    """Build the LangGraph graph wiring Router, Synthesizer, and all Experts."""

    graph = StateGraph(VTMState)

    expert_configs = load_experts(knowledge_base_dir)
    expert_ids = [expert.id for expert in expert_configs]

    graph.add_node("Router", create_router_node(expert_configs), retry_policy=LLM_NODE_RETRY)

    graph.add_node("Synthesizer", synthesizer_node, retry_policy=LLM_NODE_RETRY)

    for expert_config in expert_configs:
        node_function = create_expert_node(expert_config)
        graph.add_node(expert_config.id, node_function, retry_policy=LLM_NODE_RETRY)

    graph.set_entry_point("Router")

    graph.add_conditional_edges("Router", make_route_to_next(expert_ids))

    for expert_config in expert_configs:
        graph.add_edge(expert_config.id, "Router")

    graph.add_edge("Synthesizer", END)

    return graph.compile()
