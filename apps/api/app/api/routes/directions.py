from fastapi import APIRouter, HTTPException, status

from app.schemas.contracts import DirectionCreate, DirectionRead
from app.services import mock_store

router = APIRouter(tags=["directions"])


@router.get("/directions", response_model=list[DirectionRead])
def list_directions() -> list[DirectionRead]:
    return [DirectionRead.model_validate(item) for item in mock_store.clone(mock_store.DIRECTIONS)]


@router.post("/admin/directions", response_model=DirectionRead, status_code=status.HTTP_201_CREATED)
def create_direction(payload: DirectionCreate) -> DirectionRead:
    direction = payload.model_dump()
    direction["id"] = mock_store.make_id("direction")
    mock_store.DIRECTIONS.append(direction)
    return DirectionRead.model_validate(direction)


@router.patch("/admin/directions/{direction_id}", response_model=DirectionRead)
def update_direction(direction_id: str, payload: DirectionCreate) -> DirectionRead:
    direction = next((item for item in mock_store.DIRECTIONS if item["id"] == direction_id), None)
    if not direction:
        raise HTTPException(status_code=404, detail="Direction not found")
    direction.update(payload.model_dump())
    return DirectionRead.model_validate(direction)


@router.delete("/admin/directions/{direction_id}", response_model=DirectionRead)
def delete_direction(direction_id: str) -> DirectionRead:
    direction = next((item for item in mock_store.DIRECTIONS if item["id"] == direction_id), None)
    if not direction:
        raise HTTPException(status_code=404, detail="Direction not found")
    mock_store.DIRECTIONS.remove(direction)
    return DirectionRead.model_validate(direction)
