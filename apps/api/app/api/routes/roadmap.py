from fastapi import APIRouter, HTTPException, status

from app.schemas.contracts import RoadmapModuleCreate, RoadmapModuleRead, RoadmapResponse
from app.services import mock_store

router = APIRouter(tags=["roadmap"])


def _modules_for_direction(direction_id: str) -> list[RoadmapModuleRead]:
    modules = [item for item in mock_store.ROADMAP_MODULES if item["direction_id"] == direction_id]
    return [RoadmapModuleRead.model_validate(item) for item in modules]


@router.get("/roadmap/me", response_model=RoadmapResponse)
def roadmap_me() -> RoadmapResponse:
    user = mock_store.current_user()
    direction_id = user["profile"]["direction_id"]
    return RoadmapResponse(
        direction_id=direction_id,
        progress=68,
        ai_tip="Start with one active module and finish its practice before opening new topics.",
        modules=_modules_for_direction(direction_id),
    )


@router.get("/roadmap/directions/{direction_id}", response_model=RoadmapResponse)
def roadmap_by_direction(direction_id: str) -> RoadmapResponse:
    modules = _modules_for_direction(direction_id)
    if not modules:
        raise HTTPException(status_code=404, detail="Roadmap not found")
    return RoadmapResponse(
        direction_id=direction_id,
        progress=0,
        ai_tip="Use roadmap modules as sprint-sized learning blocks.",
        modules=modules,
    )


@router.post("/admin/roadmap/modules", response_model=RoadmapModuleRead, status_code=status.HTTP_201_CREATED)
def create_module(payload: RoadmapModuleCreate) -> RoadmapModuleRead:
    module = payload.model_dump()
    module["id"] = mock_store.make_id("module")
    mock_store.ROADMAP_MODULES.append(module)
    return RoadmapModuleRead.model_validate(module)


@router.patch("/admin/roadmap/modules/{module_id}", response_model=RoadmapModuleRead)
def update_module(module_id: str, payload: RoadmapModuleCreate) -> RoadmapModuleRead:
    module = next((item for item in mock_store.ROADMAP_MODULES if item["id"] == module_id), None)
    if not module:
        raise HTTPException(status_code=404, detail="Module not found")
    module.update(payload.model_dump())
    return RoadmapModuleRead.model_validate(module)
