"""
Проекция blackboard → строки фактов для роутера, экспертов и синтезатора.

На доску узлы графа добавляют только эксперты (срезы с ``type == "expert"``);
роутер и синтезатор состояние blackboard не трогают.
Единственное место с правилами фильтрации (что попадает в «сухие факты»).
"""

from __future__ import annotations

# (expert_id, document_id | None, no_tool_call)
_EventKey = tuple[str, str | None, bool]


def _event_key(expert_id: str, ev: dict) -> _EventKey:
    doc_id = ev.get("document_id")
    no_tool = bool(ev.get("no_tool_call"))
    if not doc_id and not no_tool:
        raise ValueError(
            f"Event from '{expert_id}' is missing both 'document_id' and 'no_tool_call'"
        )
    return (expert_id, doc_id, no_tool)


def _event_score(ev: dict) -> tuple[int, int]:
    facts = ev.get("facts") or []
    if ev.get("has_facts") and facts:
        return (1, len(facts))
    return (0, 0)


def _prefer_event(new: dict, old: dict) -> bool:
    """Поздний заход с фактами побеждает пустые; при равном счёте — более новый."""
    return _event_score(new) >= _event_score(old)


def iter_expert_events(blackboard: list):
    """(expert_id, event) для каждого события в срезах экспертов."""
    for item in blackboard:
        if item.get("type") != "expert":
            continue
        expert_id = item["expert_id"]
        for ev in item.get("events") or []:
            yield expert_id, ev


def _merge_expert_slices(blackboard: list) -> list[tuple[str, list[dict]]]:
    """
    Схлопывает повторные срезы одного эксперта (цикл Router → expert).

    Ключ: (expert_id, document_id) или no_tool_call;
    остаётся лучший event по has_facts/facts.
    """
    expert_events = iter_expert_events(blackboard)
    merged: dict[_EventKey, dict] = {}
    for expert_id, ev in expert_events:
        key = _event_key(expert_id, ev)
        if key not in merged or _prefer_event(ev, merged[key]):
            merged[key] = ev

    by_expert: dict[str, list[dict]] = {}
    for (expert_id, _, _), ev in merged.items():
        by_expert.setdefault(expert_id, []).append(ev)

    return list(by_expert.items())


def _facts_from_expert_events(expert_id: str, events: list[dict]) -> list[str]:
    out: list[str] = []
    for ev in events:
        if not ev.get("has_facts"):
            continue
        facts = ev.get("facts") or []
        if not facts:
            continue

        facts_str = "\n".join(f"- {f}" for f in facts)
        if ev.get("no_tool_call"):
            out.append(f"Ответ от {expert_id}:\n{facts_str}")
        elif doc_id := ev.get("document_id"):
            out.append(f"Факты от {expert_id} (из файла {doc_id}):\n{facts_str}")

    return out


def facts_from_blackboard(blackboard: list) -> list[str]:
    out: list[str] = []
    for expert_id, events in _merge_expert_slices(blackboard):
        out.extend(_facts_from_expert_events(expert_id, events))
    return out


def merge_blackboard_reducer(old_bb: list | None, new_updates: list | None) -> list:
    """
    Редуктор LangGraph для автоматического слияния срезов экспертов при записи.
    Гарантирует, что в состоянии графа всегда хранится только актуальный,
    отфильтрованный по скорингу список срезов без дубликатов.
    """
    old_bb = old_bb or []
    if not new_updates:
        return old_bb

    merged_slices = _merge_expert_slices(old_bb + new_updates)
    return [
        {"type": "expert", "expert_id": expert_id, "events": events}
        for expert_id, events in merged_slices
    ]
