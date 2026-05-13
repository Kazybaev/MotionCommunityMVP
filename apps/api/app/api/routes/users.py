from datetime import datetime

from fastapi import APIRouter, HTTPException

from app.schemas.contracts import MessageResponse, UserRead, UserUpdate
from app.services import mock_store

router = APIRouter(tags=["users"])


@router.get("/users/me", response_model=UserRead)
def get_me() -> UserRead:
    return UserRead.model_validate(mock_store.clone(mock_store.current_user()))


@router.patch("/users/me", response_model=UserRead)
def update_me(payload: UserUpdate) -> UserRead:
    user = mock_store.current_user()
    if payload.first_name is not None:
        user["first_name"] = payload.first_name
    if payload.last_name is not None:
        user["last_name"] = payload.last_name
    if payload.avatar_url is not None:
        user["avatar_url"] = payload.avatar_url
    if payload.profile is not None:
        user["profile"] = payload.profile.model_dump()
    user["updated_at"] = datetime.utcnow()
    return UserRead.model_validate(mock_store.clone(user))


@router.get("/users/{user_id}", response_model=UserRead)
def get_user(user_id: str) -> UserRead:
    user = mock_store.get_user(user_id)
    if not user:
      raise HTTPException(status_code=404, detail="User not found")
    return UserRead.model_validate(mock_store.clone(user))


@router.get("/admin/users", response_model=list[UserRead])
def admin_users() -> list[UserRead]:
    return [UserRead.model_validate(mock_store.clone(user)) for user in mock_store.USERS]


@router.patch("/admin/users/{user_id}", response_model=UserRead)
def admin_update_user(user_id: str, payload: UserUpdate) -> UserRead:
    user = mock_store.get_user(user_id)
    if not user:
      raise HTTPException(status_code=404, detail="User not found")
    if payload.first_name is not None:
        user["first_name"] = payload.first_name
    if payload.last_name is not None:
        user["last_name"] = payload.last_name
    if payload.avatar_url is not None:
        user["avatar_url"] = payload.avatar_url
    user["updated_at"] = datetime.utcnow()
    return UserRead.model_validate(mock_store.clone(user))


@router.delete("/admin/users/{user_id}", response_model=MessageResponse)
def admin_delete_user(user_id: str) -> MessageResponse:
    user = mock_store.get_user(user_id)
    if not user:
      raise HTTPException(status_code=404, detail="User not found")
    mock_store.USERS.remove(user)
    return MessageResponse(message="User removed")
