from dataclasses import dataclass
from pathlib import Path

from langchain_core.tools import BaseTool


@dataclass
class ExpertConfig:
    id: str
    display_name: str
    description: str
    system_prompt: str
    tool: BaseTool
    routing_rules: str = ""


@dataclass(frozen=True)
class KbDocument:
    document_id: str
    path: Path
    folder: str
    relpath: str
