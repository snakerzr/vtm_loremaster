"""Работа с историей сообщений в графе."""

from langchain_core.messages import BaseMessage, HumanMessage


def last_human_text(messages: list[BaseMessage]) -> str:
    """Текст последнего сообщения пользователя (для многоходового диалога)."""
    for m in reversed(messages):
        if isinstance(m, HumanMessage):
            return str(m.content)
    raise ValueError("В messages нет HumanMessage")
