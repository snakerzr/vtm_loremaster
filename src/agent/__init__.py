"""
Пакет ИИ-агента Vampire Storyteller.

Реализует многоагентный граф (LangGraph) для поиска и синтеза правил игры
Vampire: The Masquerade V5.

Основные компоненты:
- build_vtm_graph: Функция сборки графа (Роутер -> Эксперты -> Синтезатор).
- AgentRunner: Фасад для запуска сессий диалога с сохранением контекста и телеметрии.
"""

from __future__ import annotations

from .graph import build_vtm_graph
from .runner import AgentRunner

__all__ = [
    "build_vtm_graph",
    "AgentRunner",
]
