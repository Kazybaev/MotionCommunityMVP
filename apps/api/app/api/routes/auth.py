from datetime import datetime

from fastapi import APIRouter, HTTPException, status

from app.schemas.contracts import (
    AuthLogin,
    AuthRegister,
    ForgotPasswordRequest,
    MessageResponse,
    ResetPasswordRequest,
    TokenPair,
    UserRead,
)
from app.services import mock_store

router = APIRouter(prefix="/auth", tags=["auth"])


def _token_pair() -> TokenPair:
    return TokenPair(access_token="access-demo-token", refresh_token="refresh-demo-token")


@router.post("/register", response_model=TokenPair, status_code=status.HTTP_201_CREATED)
def register(payload: AuthRegister) -> TokenPair:
    if payload.password != payload.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match")
    return _token_pair()


@router.post("/login", response_model=TokenPair)
def login(_: AuthLogin) -> TokenPair:
    return _token_pair()


@router.post("/refresh", response_model=TokenPair)
def refresh() -> TokenPair:
    return _token_pair()


@router.post("/logout", response_model=MessageResponse)
def logout() -> MessageResponse:
    return MessageResponse(message="Logged out successfully")


@router.post("/forgot-password", response_model=MessageResponse)
def forgot_password(_: ForgotPasswordRequest) -> MessageResponse:
    return MessageResponse(message="Reset link sent")


@router.post("/reset-password", response_model=MessageResponse)
def reset_password(payload: ResetPasswordRequest) -> MessageResponse:
    if payload.password != payload.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match")
    return MessageResponse(message="Password updated")


@router.get("/me", response_model=UserRead)
def me() -> UserRead:
    user = mock_store.clone(mock_store.current_user())
    user["updated_at"] = datetime.utcnow()
    return UserRead.model_validate(user)
