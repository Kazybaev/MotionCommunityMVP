from datetime import datetime

from fastapi import APIRouter, HTTPException, status

from app.schemas.contracts import (
    MessageResponse,
    TeamApplyRequest,
    TeamCreate,
    TeamMemberCreate,
    TeamRead,
)
from app.services import mock_store

router = APIRouter(tags=["teams"])


@router.get("/teams", response_model=list[TeamRead])
def list_teams() -> list[TeamRead]:
    return [TeamRead.model_validate(item) for item in mock_store.clone(mock_store.TEAMS)]


@router.post("/teams", response_model=TeamRead, status_code=status.HTTP_201_CREATED)
def create_team(payload: TeamCreate) -> TeamRead:
    team = payload.model_dump()
    team["id"] = mock_store.make_id("team")
    team["owner_id"] = mock_store.current_user()["id"]
    team["status"] = "recruiting"
    team["created_at"] = datetime.utcnow()
    mock_store.TEAMS.append(team)
    return TeamRead.model_validate(team)


@router.get("/teams/{team_id}", response_model=TeamRead)
def get_team(team_id: str) -> TeamRead:
    team = mock_store.get_team(team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    return TeamRead.model_validate(mock_store.clone(team))


@router.post("/teams/{team_id}/apply", response_model=MessageResponse)
def apply_team(team_id: str, _: TeamApplyRequest) -> MessageResponse:
    if not mock_store.get_team(team_id):
        raise HTTPException(status_code=404, detail="Team not found")
    return MessageResponse(message="Application sent")


@router.post("/teams/{team_id}/members", response_model=MessageResponse)
def add_member(team_id: str, _: TeamMemberCreate) -> MessageResponse:
    if not mock_store.get_team(team_id):
        raise HTTPException(status_code=404, detail="Team not found")
    return MessageResponse(message="Member added")


@router.delete("/teams/{team_id}/members/{user_id}", response_model=MessageResponse)
def remove_member(team_id: str, user_id: str) -> MessageResponse:
    if not mock_store.get_team(team_id):
        raise HTTPException(status_code=404, detail="Team not found")
    if not mock_store.get_user(user_id):
        raise HTTPException(status_code=404, detail="User not found")
    return MessageResponse(message="Member removed")
