"""
Фейковая LLM для тестов: скриптованные ответы вместо сети.

Подменяет реальный ChatOpenAI в ``config["configurable"]["llm"]``, поэтому
через неё можно прогонять и отдельные узлы, и весь скомпилированный граф.

Три очереди ответов — по типу вызова, который делает продакшен-код:
- structured: словари, из которых строится инстанс схемы ``with_structured_output``
  (схема роутера создаётся динамически, поэтому храним данные, а не объекты);
- tool: ``AIMessage`` для ``llm.bind_tools(...).ainvoke(...)``;
- chat: ``AIMessage`` для обычного ``llm.ainvoke(...)`` (синтезатор).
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

    # --- скриптование ответов ---

    def queue_structured(self, **data) -> FakeLLM:
        self._structured.append(data)
        return self

    def queue_tool_calls(self, *args_list: dict, content: str = "") -> FakeLLM:
        """Ответ с tool_calls; каждый элемент — args вызова read_document."""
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
        """Ответ без tool_calls (эксперт ответил текстом или промолчал)."""
        self._tool.append(AIMessage(content=content))
        return self

    def queue_chat(self, content: str) -> FakeLLM:
        self._chat.append(AIMessage(content=content))
        return self

    # --- интерфейс, который дергает продакшен-код ---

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
