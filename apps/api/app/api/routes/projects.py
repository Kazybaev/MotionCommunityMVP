from datetime import datetime

from fastapi import APIRouter, HTTPException, status

from app.schemas.contracts import (
    MessageResponse,
    ProjectCreate,
    ProjectRead,
    ProjectTaskCreate,
    ProjectTaskRead,
    ProjectTaskUpdate,
    ProjectUpdate,
)
from app.services import mock_store

router = APIRouter(tags=["projects"])


@router.get("/projects", response_model=list[ProjectRead])
def list_projects() -> list[ProjectRead]:
    return [ProjectRead.model_validate(item) for item in mock_store.clone(mock_store.PROJECTS)]


@router.post("/projects", response_model=ProjectRead, status_code=status.HTTP_201_CREATED)
def create_project(payload: ProjectCreate) -> ProjectRead:
    project = payload.model_dump()
    project["id"] = mock_store.make_id("project")
    project["created_at"] = datetime.utcnow()
    project["tasks"] = []
    mock_store.PROJECTS.append(project)
    return ProjectRead.model_validate(project)


@router.get("/projects/{project_id}", response_model=ProjectRead)
def get_project(project_id: str) -> ProjectRead:
    project = mock_store.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return ProjectRead.model_validate(mock_store.clone(project))


@router.patch("/projects/{project_id}", response_model=ProjectRead)
def update_project(project_id: str, payload: ProjectUpdate) -> ProjectRead:
    project = mock_store.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    for key, value in payload.model_dump(exclude_none=True).items():
        project[key] = value
    return ProjectRead.model_validate(mock_store.clone(project))


@router.delete("/projects/{project_id}", response_model=MessageResponse)
def delete_project(project_id: str) -> MessageResponse:
    project = mock_store.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    mock_store.PROJECTS.remove(project)
    return MessageResponse(message="Project removed")


@router.post("/projects/{project_id}/tasks", response_model=ProjectTaskRead, status_code=status.HTTP_201_CREATED)
def create_project_task(project_id: str, payload: ProjectTaskCreate) -> ProjectTaskRead:
    project = mock_store.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    task = payload.model_dump()
    task["id"] = mock_store.make_id("project-task")
    task["project_id"] = project_id
    project["tasks"].append(task)
    return ProjectTaskRead.model_validate(task)


@router.patch("/projects/{project_id}/tasks/{task_id}", response_model=ProjectTaskRead)
def update_project_task(project_id: str, task_id: str, payload: ProjectTaskUpdate) -> ProjectTaskRead:
    project = mock_store.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    task = next((item for item in project["tasks"] if item["id"] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Project task not found")
    for key, value in payload.model_dump(exclude_none=True).items():
        task[key] = value
    return ProjectTaskRead.model_validate(task)


@router.delete("/projects/{project_id}/tasks/{task_id}", response_model=MessageResponse)
def delete_project_task(project_id: str, task_id: str) -> MessageResponse:
    project = mock_store.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    task = next((item for item in project["tasks"] if item["id"] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Project task not found")
    project["tasks"].remove(task)
    return MessageResponse(message="Project task removed")
