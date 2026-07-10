import logging
from pathlib import Path

from .knowledge_base import (
    AGENT_MD,
    DEFAULT_KB_DIR,
    get_kb_index,
    iter_kb_folders,
    parse_md_frontmatter,
)
from .tools import create_read_tool
from .types import ExpertConfig

logger = logging.getLogger(__name__)


def load_experts(knowledge_base_dir: str = DEFAULT_KB_DIR) -> list[ExpertConfig]:
    """
    Обходит папки внутри базы знаний. Если в папке есть agent.md,
    создает агента, генерирует для него список доступных файлов
    и инструмент чтения.
    """
    agents = []
    kb_path = Path(knowledge_base_dir).resolve()
    kb_index = get_kb_index(knowledge_base_dir)

    for folder in iter_kb_folders(kb_path):
        agent_file = folder / AGENT_MD
        if not agent_file.exists():
            continue

        raw_config = parse_md_frontmatter(str(agent_file))

        available_files = {
            doc.document_id: str(doc.path) for doc in kb_index.values() if doc.folder == folder.name
        }

        logger.info(
            "[%s] Найдено файлов: %d. Пример: %s",
            folder.name,
            len(available_files),
            list(available_files.keys())[:3] if available_files else "[]",
        )

        read_tool = create_read_tool(available_files)

        agent_config = ExpertConfig(
            id=raw_config.get("agent_id", f"{folder.name}_expert"),
            display_name=raw_config.get("display_name", folder.name.capitalize()),
            description=raw_config.get("description", f"Expert for {folder.name}"),
            system_prompt=raw_config.get("system_prompt", "You are a helpful assistant."),
            tool=read_tool,
            routing_rules=raw_config.get("routing_rules", ""),
        )
        agents.append(agent_config)

    return agents
