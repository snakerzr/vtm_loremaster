"""Тесты AgentRunner: сборка ответа и начального состояния (граф — стаб)."""

from langchain_core.messages import AIMessage, HumanMessage
from src.agent.runner import AgentRunner


class FakeGraph:
    def __init__(self, result: dict):
        self.result = result
        self.calls: list[tuple[dict, dict]] = []

    async def ainvoke(self, state, config):
        self.calls.append((state, config))
        return self.result


async def test_ask_appends_sources_placeholder_when_no_documents():
    graph = FakeGraph({"messages": [AIMessage(content="Тело ответа.\n\n")], "blackboard": []})
    runner = AgentRunner(graph=graph, llm=None)

    reply, trace_id = await runner.ask("вопрос", user_id="u1", session_id="s1")

    assert reply.startswith("Тело ответа.")
    assert "\n\n_Источники:_" in reply
    # Хвостовые переводы строк тела не должны раздувать разрыв
    assert "\n\n\n" not in reply


async def test_ask_builds_initial_state_and_metadata():
    graph = FakeGraph({"messages": [AIMessage(content="ok")], "blackboard": []})
    runner = AgentRunner(graph=graph, llm=None)

    await runner.ask("вопрос", user_id="u1", session_id="s1", message_id="m1")

    state, config = graph.calls[0]
    assert isinstance(state["messages"][0], HumanMessage)
    assert state["messages"][0].content == "вопрос"
    assert state["next_agents"] == []
    assert state["iteration_count"] == 0
    assert config["metadata"] == {
        "langfuse_user_id": "u1",
        "langfuse_session_id": "s1",
        "message_id": "m1",
    }


async def test_ask_omits_message_id_when_not_given():
    graph = FakeGraph({"messages": [AIMessage(content="ok")], "blackboard": []})
    runner = AgentRunner(graph=graph, llm=None)

    await runner.ask("вопрос", user_id="u1", session_id="s1")

    _, config = graph.calls[0]
    assert "message_id" not in config["metadata"]
