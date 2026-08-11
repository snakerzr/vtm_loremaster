"""
Vampire Storyteller AI agent package.

Implements a multi-agent LangGraph for looking up and synthesizing
Vampire: The Masquerade V5 rules.

Main components:
- build_vtm_graph: Builds the graph (Router -> Experts -> Synthesizer).
- AgentRunner: Facade for running dialog sessions with context and telemetry.
"""

from __future__ import annotations

from .graph import build_vtm_graph
from .runner import AgentRunner

__all__ = [
    "build_vtm_graph",
    "AgentRunner",
]
