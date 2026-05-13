from datetime import datetime

from fastapi import APIRouter, HTTPException

from app.schemas.contracts import AiChatRead, AiChatRequest, AiChatResponse, MessageResponse
from app.services import ai_mentor, mock_store

router = APIRouter(prefix="/ai", tags=["ai"])


@router.post("/chat", response_model=AiChatResponse)
def chat(payload: AiChatRequest) -> AiChatResponse:
    chat = mock_store.get_chat(payload.chat_id) if payload.chat_id else None

    if not chat:
        chat = {
            "id": mock_store.make_id("chat"),
            "user_id": mock_store.current_user()["id"],
            "title": payload.message[:40],
            "created_at": datetime.utcnow(),
            "messages": [],
        }
        mock_store.AI_CHATS.append(chat)

    chat["messages"].append(
        {"role": "user", "content": payload.message, "created_at": datetime.utcnow()}
    )
    reply = ai_mentor.build_reply(payload)
    chat["messages"].append(
        {"role": "assistant", "content": reply, "created_at": datetime.utcnow()}
    )
    return AiChatResponse(chat_id=chat["id"], message=reply, created_at=datetime.utcnow())


@router.get("/chats", response_model=list[AiChatRead])
def list_chats() -> list[AiChatRead]:
    return [AiChatRead.model_validate(item) for item in mock_store.clone(mock_store.AI_CHATS)]


@router.get("/chats/{chat_id}", response_model=AiChatRead)
def get_chat(chat_id: str) -> AiChatRead:
    chat = mock_store.get_chat(chat_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    return AiChatRead.model_validate(mock_store.clone(chat))


@router.delete("/chats/{chat_id}", response_model=MessageResponse)
def delete_chat(chat_id: str) -> MessageResponse:
    chat = mock_store.get_chat(chat_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    mock_store.AI_CHATS.remove(chat)
    return MessageResponse(message="Chat deleted")
