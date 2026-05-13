from fastapi import APIRouter, HTTPException, status

from app.schemas.contracts import FeedCommentCreate, FeedPostCreate, FeedPostRead, MessageResponse
from app.services import mock_store

router = APIRouter(tags=["feed"])


@router.get("/feed", response_model=list[FeedPostRead])
def list_feed() -> list[FeedPostRead]:
    return [FeedPostRead.model_validate(item) for item in mock_store.clone(mock_store.FEED_POSTS)]


@router.post("/feed", response_model=FeedPostRead, status_code=status.HTTP_201_CREATED)
def create_post(payload: FeedPostCreate) -> FeedPostRead:
    post = {
        "id": mock_store.make_id("feed"),
        "author": f"{mock_store.current_user()['first_name']} {mock_store.current_user()['last_name'][0]}.",
        "role": mock_store.current_user()["role"],
        "date": "2026-05-12",
        "text": payload.text,
        "tags": payload.tags,
        "likes": 0,
    }
    mock_store.FEED_POSTS.append(post)
    return FeedPostRead.model_validate(post)


@router.post("/feed/{post_id}/like", response_model=FeedPostRead)
def like_post(post_id: str) -> FeedPostRead:
    post = next((item for item in mock_store.FEED_POSTS if item["id"] == post_id), None)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    post["likes"] += 1
    return FeedPostRead.model_validate(post)


@router.post("/feed/{post_id}/comments", response_model=MessageResponse)
def comment_post(post_id: str, _: FeedCommentCreate) -> MessageResponse:
    post = next((item for item in mock_store.FEED_POSTS if item["id"] == post_id), None)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return MessageResponse(message="Comment added")
