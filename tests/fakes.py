"""
Fake LLM for tests: scripted responses instead of network calls.

Replaces the real ChatOpenAI in ``config["configurable"]["llm"]``, so it can
exercise both individual nodes and the entire compiled graph.

Three response queues correspond to the call types used by production code:
- structured: dictionaries used to build a ``with_structured_output`` schema
  instance (the router schema is created dynamically, so data is stored instead
  of objects);
- tool: ``AIMessage`` for ``llm.bind_tools(...).ainvoke(...)``;
- chat: ``AIMessage`` for regular ``llm.ainvoke(...)`` calls (the synthesizer).
"""

from __future__ import annotations

from collections import deque

from langchain_core.messages import AIMessage


class FakeLLM:
    def __init__(self):
        self._structured: deque[dict] = deque()
        self._tool: deque[AIMessage] = deque()
        self._chat: deque[AIMessage] = deque()
        self.prompts: list[str] = []

    # --- scripted responses ---

    def queue_structured(self, **data) -> FakeLLM:
        self._structured.append(data)
        return self

    def queue_tool_calls(self, *args_list: dict, content: str = "") -> FakeLLM:
        """Response with tool_calls; each item contains args for read_document."""
        calls = [
            {
                "name": "read_document",
                "args": args,
                "id": f"call_{i}",
                "type": "tool_call",
            }
            for i, args in enumerate(args_list)
        ]
        self._tool.append(AIMessage(content=content, tool_calls=calls))
        return self

    def queue_tool_text(self, content: str) -> FakeLLM:
        """Response without tool_calls (the expert replied with text or stayed silent)."""
        self._tool.append(AIMessage(content=content))
        return self

    def queue_chat(self, content: str) -> FakeLLM:
        self._chat.append(AIMessage(content=content))
        return self

    # --- interface invoked by production code ---

    def with_structured_output(self, schema, **kwargs):
        return _StructuredFake(self, schema)

    def bind_tools(self, tools):
        return _QueueRunnable(self, self._tool)

    async def ainvoke(self, messages, **kwargs):
        self._record(messages)
        return self._chat.popleft()

    def _record(self, messages):
        if isinstance(messages, str):
            self.prompts.append(messages)
            return
        self.prompts.append("\n".join(str(m.content) for m in messages))


class _QueueRunnable:
    def __init__(self, owner: FakeLLM, queue: deque):
        self._owner = owner
        self._queue = queue

    async def ainvoke(self, messages, **kwargs):
        self._owner._record(messages)
        return self._queue.popleft()


class _StructuredFake:
    def __init__(self, owner: FakeLLM, schema):
        self._owner = owner
        self._schema = schema

    async def ainvoke(self, messages, **kwargs):
        self._owner._record(messages)
        return self._schema(**self._owner._structured.popleft())
