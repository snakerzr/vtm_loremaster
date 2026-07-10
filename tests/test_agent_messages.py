import pytest
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from src.agent.messages import last_human_text


def test_returns_last_human_message():
    messages = [
        HumanMessage(content="первый вопрос"),
        AIMessage(content="ответ"),
        HumanMessage(content="второй вопрос"),
        AIMessage(content="ещё ответ"),
    ]
    assert last_human_text(messages) == "второй вопрос"


def test_raises_when_no_human_message():
    with pytest.raises(ValueError):
        last_human_text([SystemMessage(content="prompt"), AIMessage(content="hi")])
