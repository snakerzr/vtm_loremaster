from langchain_core.messages import HumanMessage
from src.agent.sources import sources_appendix
from src.agent.state import VTMState, reset_blackboard
from src.telemetry.openrouter_langfuse_callback import OpenRouterLangfuseCallbackHandler


class AgentRunner:
    """Фасад для удобного запуска графа агентов из любых интерфейсов."""

    def __init__(self, graph, llm):
        self.graph = graph
        self.llm = llm

    async def ask(
        self,
        text: str,
        user_id: str,
        session_id: str,
        message_id: str | None = None,
    ) -> tuple[str, str | None]:
        """
        Запускает граф и возвращает готовый текст ответа и trace_id.
        """
        state: VTMState = {
            "messages": [HumanMessage(content=text)],
            "blackboard": reset_blackboard(),
            "next_agents": [],
            "iteration_count": 0,
        }

        langfuse_cb = OpenRouterLangfuseCallbackHandler()
        metadata = {
            "langfuse_user_id": user_id,
            "langfuse_session_id": session_id,
        }
        if message_id:
            metadata["message_id"] = message_id

        run_config = {
            "callbacks": [langfuse_cb],
            "metadata": metadata,
            "configurable": {"llm": self.llm},
        }

        result = await self.graph.ainvoke(state, run_config)

        body = str(result["messages"][-1].content or "").rstrip()
        sources = sources_appendix(result["blackboard"])
        reply_text = body + "\n\n" + sources

        trace_id = getattr(langfuse_cb, "last_trace_id", None)
        return reply_text, str(trace_id).strip() if trace_id else None
