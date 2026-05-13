from fastapi import APIRouter

from app.schemas.contracts import AnalyticsOverview
from app.services import mock_store

router = APIRouter(prefix="/admin/analytics", tags=["analytics"])


@router.get("/overview", response_model=AnalyticsOverview)
def overview() -> AnalyticsOverview:
    return AnalyticsOverview.model_validate(mock_store.clone(mock_store.ANALYTICS))


@router.get("/users", response_model=dict[str, int])
def users_analytics() -> dict[str, int]:
    return {"participants": 1094, "mentors": 46, "teamleads": 32, "admins": 8}


@router.get("/projects", response_model=dict[str, int])
def projects_analytics() -> dict[str, int]:
    return {"idea": 19, "mvp": 14, "production": 5}
