from fastapi import APIRouter

from app.schemas.contracts import AchievementRead
from app.services import mock_store

router = APIRouter(tags=["achievements"])


@router.get("/achievements/me", response_model=list[AchievementRead])
def my_achievements() -> list[AchievementRead]:
    return [AchievementRead.model_validate(item) for item in mock_store.clone(mock_store.ACHIEVEMENTS)]


@router.get("/achievements", response_model=list[AchievementRead])
def list_achievements() -> list[AchievementRead]:
    return [AchievementRead.model_validate(item) for item in mock_store.clone(mock_store.ACHIEVEMENTS)]
