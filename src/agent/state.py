import operator
from typing import Annotated, TypedDict

from langgraph.types import Overwrite
from src.agent.blackboard import merge_blackboard_reducer


class VTMState(TypedDict):
    messages: Annotated[list, operator.add]
    blackboard: Annotated[list, merge_blackboard_reducer]
    next_agents: list
    iteration_count: int


def reset_blackboard() -> Overwrite:
    return Overwrite([])
