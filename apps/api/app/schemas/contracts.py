from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


UserRole = Literal["guest", "participant", "mentor", "teamlead", "admin"]
Level = Literal["beginner", "junior", "middle"]
TaskStatus = Literal[
    "not_started",
    "in_progress",
    "submitted",
    "needs_fix",
    "completed",
    "rejected",
]
ProjectStatus = Literal["idea", "MVP", "production"]


class MessageResponse(BaseModel):
    message: str


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class ProfileRead(BaseModel):
    bio: str | None = None
    direction_id: str | None = None
    level: Level | None = None
    goal: str | None = None
    github_url: str | None = None
    telegram_url: str | None = None
    linkedin_url: str | None = None
    skills: list[str] = Field(default_factory=list)
    city: str | None = None
    country: str | None = None


class UserRead(BaseModel):
    id: str
    email: EmailStr
    first_name: str
    last_name: str
    role: UserRole
    avatar_url: str | None = None
    is_active: bool = True
    created_at: datetime
    updated_at: datetime
    profile: ProfileRead | None = None

    model_config = ConfigDict(from_attributes=True)


class UserUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    avatar_url: str | None = None
    profile: ProfileRead | None = None


class AuthRegister(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password: str
    confirm_password: str
    role: Literal["participant", "mentor"] = "participant"
    accepted_rules: bool = True


class AuthLogin(BaseModel):
    email: EmailStr
    password: str


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str
    password: str
    confirm_password: str


class DirectionRead(BaseModel):
    id: str
    title: str
    slug: str
    description: str
    icon: str | None = None
    is_active: bool = True


class DirectionCreate(BaseModel):
    title: str
    slug: str
    description: str
    icon: str | None = None
    is_active: bool = True


class RoadmapModuleRead(BaseModel):
    id: str
    direction_id: str
    title: str
    description: str
    order: int
    is_active: bool = True


class RoadmapModuleCreate(BaseModel):
    direction_id: str
    title: str
    description: str
    order: int
    is_active: bool = True


class RoadmapResponse(BaseModel):
    direction_id: str
    progress: int
    ai_tip: str
    modules: list[RoadmapModuleRead]


class TaskRead(BaseModel):
    id: str
    module_id: str
    title: str
    description: str
    requirements: list[str] = Field(default_factory=list)
    difficulty: Literal["easy", "medium", "hard"]
    deadline_days: int
    tags: list[str] = Field(default_factory=list)
    created_by: str | None = None
    created_at: datetime
    status: TaskStatus = "not_started"


class TaskCreate(BaseModel):
    module_id: str
    title: str
    description: str
    requirements: list[str] = Field(default_factory=list)
    difficulty: Literal["easy", "medium", "hard"]
    deadline_days: int
    tags: list[str] = Field(default_factory=list)


class SubmissionRead(BaseModel):
    id: str
    task_id: str
    user_id: str
    github_url: str
    comment: str | None = None
    status: TaskStatus
    mentor_comment: str | None = None
    score: int | None = None
    submitted_at: datetime
    reviewed_at: datetime | None = None


class SubmissionCreate(BaseModel):
    github_url: str
    comment: str | None = None


class SubmissionReview(BaseModel):
    status: Literal["needs_fix", "completed", "rejected"]
    mentor_comment: str
    score: int | None = None


class TeamRead(BaseModel):
    id: str
    name: str
    description: str
    owner_id: str
    status: str
    created_at: datetime
    directions: list[str] = Field(default_factory=list)
    required_roles: list[str] = Field(default_factory=list)
    work_format: str | None = None
    contact_url: str | None = None


class TeamCreate(BaseModel):
    name: str
    description: str
    directions: list[str] = Field(default_factory=list)
    required_roles: list[str] = Field(default_factory=list)
    work_format: str | None = None
    contact_url: str | None = None


class TeamMemberCreate(BaseModel):
    user_id: str
    role: str


class TeamApplyRequest(BaseModel):
    message: str | None = None


class ProjectTaskRead(BaseModel):
    id: str
    project_id: str
    title: str
    description: str
    assignee_id: str | None = None
    status: str
    priority: str
    deadline: datetime | None = None
    order: int


class ProjectTaskCreate(BaseModel):
    title: str
    description: str
    assignee_id: str | None = None
    status: str = "backlog"
    priority: str = "medium"
    deadline: datetime | None = None
    order: int = 0


class ProjectTaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    assignee_id: str | None = None
    status: str | None = None
    priority: str | None = None
    deadline: datetime | None = None
    order: int | None = None


class ProjectRead(BaseModel):
    id: str
    team_id: str
    name: str
    description: str
    cover_url: str | None = None
    status: ProjectStatus
    stack: list[str] = Field(default_factory=list)
    is_public: bool = True
    created_at: datetime
    tasks: list[ProjectTaskRead] = Field(default_factory=list)


class ProjectCreate(BaseModel):
    team_id: str
    name: str
    description: str
    cover_url: str | None = None
    status: ProjectStatus = "idea"
    stack: list[str] = Field(default_factory=list)
    is_public: bool = True


class ProjectUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    cover_url: str | None = None
    status: ProjectStatus | None = None
    stack: list[str] | None = None
    is_public: bool | None = None


class FeedPostRead(BaseModel):
    id: str
    author: str
    role: str
    date: str
    text: str
    tags: list[str] = Field(default_factory=list)
    likes: int = 0


class FeedPostCreate(BaseModel):
    text: str
    tags: list[str] = Field(default_factory=list)


class FeedCommentCreate(BaseModel):
    text: str


class AchievementRead(BaseModel):
    id: str
    title: str
    description: str
    icon: str | None = None
    condition_type: str
    earned_at: datetime | None = None


class AiChatRequest(BaseModel):
    message: str
    chat_id: str | None = None
    context_type: Literal["general", "task", "project"] = "general"
    context_id: str | None = None


class AiMessageRead(BaseModel):
    role: Literal["user", "assistant"]
    content: str
    created_at: datetime


class AiChatRead(BaseModel):
    id: str
    user_id: str
    title: str
    created_at: datetime
    messages: list[AiMessageRead] = Field(default_factory=list)


class AiChatResponse(BaseModel):
    chat_id: str
    message: str
    created_at: datetime


class AnalyticsOverview(BaseModel):
    users_count: int
    active_users: int
    completed_tasks: int
    active_teams: int
    mvp_projects: int
    production_projects: int
    retention: float
    conversion_free_to_paid: float
