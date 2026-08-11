# ruff: noqa: E501
import logging

from langchain_core.messages import SystemMessage
from langchain_core.runnables import RunnableConfig
from pydantic import BaseModel, Field, create_model
from src.agent.blackboard import facts_from_blackboard
from src.agent.messages import last_human_text
from src.agent.state import VTMState

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are the lead Storyteller for Vampire: The Masquerade V5.
Your task is to analyze the player's question and decide which of your experts should look up the rules in the books.

Player's question: "{question}"

Facts already found by experts in previous steps:
{facts_text}

Available experts:
{available_experts}

INSTRUCTIONS:
1. Read the question and the gathered facts.
2. If the facts ALREADY CONTAIN all the information needed for an answer, return an empty list [].
3. If information is missing, return a list of the IDs of the experts whose areas of responsibility cover the question.

EXPERT SELECTION LOGIC (Important):
{routing_rules_text}

EXAMPLES (Which experts to call):
- Question: "How many dice do I roll to dodge a gunshot?" -> ['mechanics_expert'] (basic combat mechanics)
- Question: "Why do Toreador need art, and why can they fall into a trance?" -> ['clans_expert'] (description of a clan Compulsion)
- Question: "How does the Animalism power 'Eyes of the Beast' work?" -> ['disciplines_expert'] (a straightforward Discipline power description)
- Question: "Can a vampire with Fortitude absorb Aggravated damage?" -> ['disciplines_expert', 'mechanics_expert'] (requires both the Fortitude description and the general rules for Aggravated damage)
- Question: "What happens if I fail a Rouse Check when activating Celerity?" -> ['disciplines_expert', 'mechanics_expert'] (Celerity is a Discipline, while a Rouse Check is a general mechanic)
- Question: "How does a Messy Critical work for a Tremere casting a Ritual?" -> ['clans_expert', 'disciplines_expert', 'mechanics_expert'] (Messy Critical is a mechanic, Tremere is a clan, and a Ritual is part of a Discipline)
- Question: "Can I use Blood Surge to increase a Persuasion roll?" -> ['mechanics_expert', 'skills_expert'] (Blood Surge and Skill tests are core rules)
- Question: "At what Dominate level is the memory-erasing power available?" -> ['disciplines_expert'] (a question about Discipline structure)
- Question: "What is the Banu Haqim Bane, and how does it affect feeding and Hunger?" -> ['clans_expert', 'mechanics_expert'] (the Bane belongs to the clan, while feeding and Hunger are game mechanics)
- Question: "Which Amalgams can I take if I have Protean and Dominate?" -> ['disciplines_expert'] (Amalgams are a Discipline mechanic)
- Question: "What is Diablerie, and why is it forbidden?" -> ['lore_expert']
- Question: "Who is Caine in vampire mythology?" -> ['lore_expert']
- Question: "How does the Camarilla differ from the Anarch Movement?" -> ['factions_expert']
- Question: "How does the Second Inquisition track vampires?" -> ['factions_expert']
- Question: "What is the Wits Attribute used for?" -> ['attributes_expert']"""


def get_router_schema(agent_ids: list[str]) -> type[BaseModel]:
    """
    Return a dynamic Pydantic class for the router.
    The field description includes the available agent IDs so the LLM knows
    which options it can choose from.
    """
    dynamic_description = (
        f"List of expert IDs to call. "
        f"Available options (choose strictly from these): {agent_ids}. "
        f"Return an empty list [] if enough facts have been gathered."
    )

    DynamicRouterDecision = create_model(
        "RouterDecision",
        next_agents=(list[str], Field(description=dynamic_description)),
    )

    return DynamicRouterDecision


def create_router_node(agents: list):
    """
    Create the router node.
    """
    agent_ids = [a.id for a in agents]

    RouterDecisionSchema = get_router_schema(agent_ids)

    rules_text = "\n".join([f"- Call '{a.id}', {a.routing_rules}" for a in agents])

    async def router_node(state: VTMState, config: RunnableConfig):
        llm = config["configurable"].get("llm")

        question = last_human_text(state["messages"])
        facts = facts_from_blackboard(state.get("blackboard", []))
        facts_text = "\n".join(facts) if facts else "No facts have been gathered yet."

        system_prompt = SYSTEM_PROMPT.format(
            question=question,
            facts_text=facts_text,
            available_experts=", ".join(agent_ids),
            routing_rules_text=rules_text,
        )

        structured_llm = llm.with_structured_output(
            RouterDecisionSchema,
            method="json_schema",
            strict=True,
        )

        decision = await structured_llm.ainvoke([SystemMessage(content=system_prompt)])

        logger.debug(f"[ROUTER] Decision: call {decision.next_agents}")

        current_iter = state.get("iteration_count", 0)
        return {
            "next_agents": decision.next_agents,
            "iteration_count": current_iter + 1,
        }

    return router_node
