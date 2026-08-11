"""Unit tests for the Router → experts/Synthesizer conditional edge."""

from src.agent.graph import MAX_ITERATIONS, make_route_to_next

route = make_route_to_next(["clans_expert", "lore_expert"])


def test_empty_next_agents_goes_to_synthesizer():
    assert route({"next_agents": [], "iteration_count": 1}) == "Synthesizer"


def test_missing_keys_goes_to_synthesizer():
    assert route({}) == "Synthesizer"


def test_valid_experts_pass_through():
    state = {"next_agents": ["clans_expert", "lore_expert"], "iteration_count": 1}
    assert route(state) == ["clans_expert", "lore_expert"]


def test_unknown_expert_ids_are_filtered_out():
    state = {
        "next_agents": ["clans_expert", "hallucinated_expert"],
        "iteration_count": 1,
    }
    assert route(state) == ["clans_expert"]


def test_only_unknown_ids_goes_to_synthesizer():
    state = {"next_agents": ["hallucinated_expert"], "iteration_count": 1}
    assert route(state) == "Synthesizer"


def test_iteration_limit_forces_synthesizer():
    state = {"next_agents": ["clans_expert"], "iteration_count": MAX_ITERATIONS}
    assert route(state) == "Synthesizer"


def test_below_iteration_limit_still_routes():
    state = {"next_agents": ["clans_expert"], "iteration_count": MAX_ITERATIONS - 1}
    assert route(state) == ["clans_expert"]
