from datetime import datetime

from fastapi import APIRouter, HTTPException, status

from app.schemas.contracts import (
    MessageResponse,
    SubmissionCreate,
    SubmissionRead,
    SubmissionReview,
    TaskCreate,
    TaskRead,
)
from app.services import mock_store

router = APIRouter(tags=["tasks"])


@router.get("/tasks", response_model=list[TaskRead])
def list_tasks() -> list[TaskRead]:
    return [TaskRead.model_validate(item) for item in mock_store.clone(mock_store.TASKS)]


@router.get("/tasks/{task_id}", response_model=TaskRead)
def get_task(task_id: str) -> TaskRead:
    task = mock_store.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskRead.model_validate(mock_store.clone(task))


@router.post("/admin/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate) -> TaskRead:
    task = payload.model_dump()
    task["id"] = mock_store.make_id("task")
    task["created_by"] = mock_store.current_user()["id"]
    task["created_at"] = datetime.utcnow()
    task["status"] = "not_started"
    mock_store.TASKS.append(task)
    return TaskRead.model_validate(task)


@router.patch("/admin/tasks/{task_id}", response_model=TaskRead)
def update_task(task_id: str, payload: TaskCreate) -> TaskRead:
    task = mock_store.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.update(payload.model_dump())
    return TaskRead.model_validate(task)


@router.post("/tasks/{task_id}/start", response_model=TaskRead)
def start_task(task_id: str) -> TaskRead:
    task = mock_store.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task["status"] = "in_progress"
    return TaskRead.model_validate(task)


@router.post("/tasks/{task_id}/submit", response_model=SubmissionRead)
def submit_task(task_id: str, payload: SubmissionCreate) -> SubmissionRead:
    task = mock_store.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task["status"] = "submitted"
    submission = {
        "id": mock_store.make_id("submission"),
        "task_id": task_id,
        "user_id": mock_store.current_user()["id"],
        "github_url": payload.github_url,
        "comment": payload.comment,
        "status": "submitted",
        "mentor_comment": None,
        "score": None,
        "submitted_at": datetime.utcnow(),
        "reviewed_at": None,
    }
    mock_store.SUBMISSIONS.append(submission)
    return SubmissionRead.model_validate(submission)


@router.get("/submissions/me", response_model=list[SubmissionRead])
def my_submissions() -> list[SubmissionRead]:
    current_user_id = mock_store.current_user()["id"]
    submissions = [item for item in mock_store.SUBMISSIONS if item["user_id"] == current_user_id]
    return [SubmissionRead.model_validate(item) for item in mock_store.clone(submissions)]


@router.get("/admin/submissions", response_model=list[SubmissionRead])
def admin_submissions() -> list[SubmissionRead]:
    return [SubmissionRead.model_validate(item) for item in mock_store.clone(mock_store.SUBMISSIONS)]


@router.patch("/admin/submissions/{submission_id}/review", response_model=SubmissionRead)
def review_submission(submission_id: str, payload: SubmissionReview) -> SubmissionRead:
    submission = next((item for item in mock_store.SUBMISSIONS if item["id"] == submission_id), None)
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")
    submission["status"] = payload.status
    submission["mentor_comment"] = payload.mentor_comment
    submission["score"] = payload.score
    submission["reviewed_at"] = datetime.utcnow()
    return SubmissionRead.model_validate(submission)
