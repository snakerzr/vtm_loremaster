# ruff: noqa: E501
import logging

from langchain_core.messages import SystemMessage
from langchain_core.runnables import RunnableConfig
from src.agent.blackboard import facts_from_blackboard
from src.agent.messages import last_human_text
from src.agent.state import VTMState

logger = logging.getLogger(__name__)


async def synthesizer_node(state: VTMState, config: RunnableConfig):
    logger.debug("\n--- [SYNTHESIZER] Composing final answer ---")
    llm = config["configurable"].get("llm")

    question = last_human_text(state["messages"])
    facts = "\n".join(facts_from_blackboard(state.get("blackboard", [])))

    prompt = f"""You are an experienced Storyteller for Vampire: The Masquerade V5.
Your task is to answer the player's question using STRICTLY the facts gathered by your assistants.

Player's question: {question}

Gathered facts (excerpts from the rulebooks):
{facts}

INSTRUCTIONS:
- VERY IMPORTANT: Confirm that the player's question actually concerns the setting, lore, or rules of Vampire: The Masquerade V5. If the question concerns the real world or topics unrelated to the game (out of domain), explicitly refuse: "I can only answer questions about Vampire: The Masquerade V5 lore and rules." Do not stretch game mechanics to fit real-world or mundane tasks.
- Answer directly and concisely, like a rules reference.
- Do not use florid prose, greetings, or filler ("Greetings, childe of Caine...").
- If the facts do not contain an exact answer to the question, say: "The rules provide no exact information about this."
- Use lists to enumerate mechanics or dice when appropriate.
- Structure the answer with ATX headings: `#` for major sections and `##` or `###` for meaningful subsections.
- Format section headings only with `#` / `##` / `###`; do not use bold text (`**...**`) as headings.
- Do not use tables.
- Do not overstate or infer beyond the facts: if they say only that Hunger dice may be included in a pool or that a rule applies to rolls involving Disciplines, do not infer that any one Discipline is especially prone to an outcome such as a Messy Critical.
- If the question combines a general mechanic with a specific context, such as a Discipline used in combat, first describe the general conditions and consequences supported by the facts. Connect them to the question's context only when the facts explicitly establish that connection, such as a narrative result of "excessive brutality" when the mechanic triggers in that context.
"""
    response = await llm.ainvoke([SystemMessage(content=prompt)])
    return {"messages": [response]}
