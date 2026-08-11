"""Helpers for message history in the graph."""

from langchain_core.messages import BaseMessage, HumanMessage


def last_human_text(messages: list[BaseMessage]) -> str:
    """Text of the latest user message (for multi-turn dialog)."""
    for m in reversed(messages):
        if isinstance(m, HumanMessage):
            return str(m.content)
    raise ValueError("No HumanMessage in messages")
