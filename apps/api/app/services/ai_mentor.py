from __future__ import annotations

from app.schemas.contracts import AiChatRequest
from app.services import mock_store


def build_reply(payload: AiChatRequest) -> str:
    user = mock_store.current_user()
    profile = user.get("profile", {})
    direction = profile.get("direction_id", "general")
    level = profile.get("level", "junior")

    if payload.context_type == "task":
        return (
            f"Ты сейчас на направлении {direction} и уровне {level}. "
            "Разбей задачу на минимальный рабочий сценарий: схема данных, happy path, защита endpoint и только потом edge cases."
        )

    if payload.context_type == "project":
        return (
            "Для проекта сначала зафиксируй MVP-границы на одну неделю, затем выдели один measurable outcome и привяжи backlog к нему."
        )

    return (
        "Сфокусируйся на одном шаге за раз: сначала пойми цель, затем сделай маленькую рабочую версию и только после этого улучшай архитектуру."
    )
