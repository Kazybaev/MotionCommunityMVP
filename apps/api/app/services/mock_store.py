from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timedelta
from uuid import uuid4


def _id() -> str:
    return str(uuid4())


NOW = datetime.utcnow()

USERS = [
    {
        "id": "user-1",
        "email": "amina@motion.community",
        "first_name": "Amina",
        "last_name": "Tursunova",
        "role": "participant",
        "avatar_url": None,
        "is_active": True,
        "created_at": NOW - timedelta(days=45),
        "updated_at": NOW,
        "profile": {
            "bio": "Junior backend developer growing through real product tasks.",
            "direction_id": "direction-backend",
            "level": "junior",
            "goal": "make_project",
            "github_url": "https://github.com/amina-motion",
            "telegram_url": "https://t.me/amina_motion",
            "linkedin_url": "https://linkedin.com/in/amina-motion",
            "skills": ["Python", "FastAPI", "PostgreSQL"],
            "city": "Bishkek",
            "country": "Kyrgyzstan",
        },
    }
]

DIRECTIONS = [
    {
        "id": "direction-backend",
        "title": "Backend Development",
        "slug": "backend",
        "description": "Python, FastAPI, PostgreSQL, Docker and product backend practice.",
        "icon": "server",
        "is_active": True,
    },
    {
        "id": "direction-frontend",
        "title": "Frontend Development",
        "slug": "frontend",
        "description": "React, Next.js and strong product UI implementation.",
        "icon": "layout",
        "is_active": True,
    },
]

ROADMAP_MODULES = [
    {
        "id": "module-python",
        "direction_id": "direction-backend",
        "title": "Python Basics",
        "description": "Syntax, functions and practical mini-tasks.",
        "order": 1,
        "is_active": True,
    },
    {
        "id": "module-fastapi",
        "direction_id": "direction-backend",
        "title": "FastAPI",
        "description": "Routing, validation, dependency injection and docs.",
        "order": 2,
        "is_active": True,
    },
    {
        "id": "module-postgres",
        "direction_id": "direction-backend",
        "title": "PostgreSQL",
        "description": "Data modeling, SQL and persistence.",
        "order": 3,
        "is_active": True,
    },
]

TASKS = [
    {
        "id": "task-fastapi-auth",
        "module_id": "module-fastapi",
        "title": "Build JWT auth in FastAPI",
        "description": "Implement register, login, refresh and me endpoints.",
        "requirements": [
            "Use password hashing.",
            "Add access and refresh tokens.",
            "Protect the current user endpoint.",
        ],
        "difficulty": "medium",
        "deadline_days": 7,
        "tags": ["FastAPI", "JWT", "Security"],
        "created_by": "user-1",
        "created_at": NOW - timedelta(days=3),
        "status": "in_progress",
    },
    {
        "id": "task-roadmap-ui",
        "module_id": "module-python",
        "title": "Create roadmap UI",
        "description": "Build roadmap cards and progress UI for dashboard.",
        "requirements": [
            "Responsive grid.",
            "Active, locked and completed states.",
            "Progress bar animation.",
        ],
        "difficulty": "easy",
        "deadline_days": 5,
        "tags": ["Next.js", "Tailwind", "UI"],
        "created_by": "user-1",
        "created_at": NOW - timedelta(days=2),
        "status": "submitted",
    },
]

SUBMISSIONS = [
    {
        "id": "submission-1",
        "task_id": "task-roadmap-ui",
        "user_id": "user-1",
        "github_url": "https://github.com/amina-motion/roadmap-ui",
        "comment": "Built responsive cards and progress bar.",
        "status": "submitted",
        "mentor_comment": None,
        "score": None,
        "submitted_at": NOW - timedelta(hours=12),
        "reviewed_at": None,
    }
]

TEAMS = [
    {
        "id": "team-delta",
        "name": "Delta Builders",
        "description": "Building an AI support copilot as a community MVP.",
        "owner_id": "user-1",
        "status": "recruiting",
        "created_at": NOW - timedelta(days=10),
        "directions": ["backend", "product", "frontend"],
        "required_roles": ["Backend", "Prompt Engineer", "Product"],
        "work_format": "remote",
        "contact_url": "https://t.me/delta_builders",
    }
]

PROJECTS = [
    {
        "id": "project-motion-labs",
        "team_id": "team-delta",
        "name": "Motion Labs",
        "description": "Community platform for onboarding, teams, tasks and AI mentorship.",
        "cover_url": None,
        "status": "MVP",
        "stack": ["Next.js", "FastAPI", "PostgreSQL", "OpenAI"],
        "is_public": True,
        "created_at": NOW - timedelta(days=9),
        "tasks": [
            {
                "id": "project-task-1",
                "project_id": "project-motion-labs",
                "title": "Dashboard MVP",
                "description": "Ship dashboard cards and activity pulse.",
                "assignee_id": "user-1",
                "status": "in_progress",
                "priority": "high",
                "deadline": NOW + timedelta(days=4),
                "order": 1,
            }
        ],
    }
]

FEED_POSTS = [
    {
        "id": "feed-1",
        "author": "Amina T.",
        "role": "Backend Trainee",
        "date": "2026-05-11",
        "text": "Closed my first auth task and opened a cleaner PR than ever before.",
        "tags": ["backend", "progress"],
        "likes": 14,
    }
]

ACHIEVEMENTS = [
    {
        "id": "achievement-first-task",
        "title": "First Task Completed",
        "description": "Closed the first practical task in Motion Community.",
        "icon": "rocket",
        "condition_type": "task_completed",
        "earned_at": NOW - timedelta(days=7),
    },
    {
        "id": "achievement-ai-explorer",
        "title": "AI Explorer",
        "description": "Completed 25 useful sessions with AI Mentor.",
        "icon": "sparkles",
        "condition_type": "ai_sessions",
        "earned_at": NOW - timedelta(days=2),
    },
]

AI_CHATS = [
    {
        "id": "chat-1",
        "user_id": "user-1",
        "title": "FastAPI auth help",
        "created_at": NOW - timedelta(days=1),
        "messages": [
            {
                "role": "assistant",
                "content": "Start with the happy path and only then expand edge cases.",
                "created_at": NOW - timedelta(days=1),
            }
        ],
    }
]

ANALYTICS = {
    "users_count": 1284,
    "active_users": 612,
    "completed_tasks": 4912,
    "active_teams": 38,
    "mvp_projects": 14,
    "production_projects": 5,
    "retention": 0.63,
    "conversion_free_to_paid": 0.086,
}


def clone(value):
    return deepcopy(value)


def current_user():
    return USERS[0]


def get_user(user_id: str):
    return next((user for user in USERS if user["id"] == user_id), None)


def get_task(task_id: str):
    return next((task for task in TASKS if task["id"] == task_id), None)


def get_project(project_id: str):
    return next((project for project in PROJECTS if project["id"] == project_id), None)


def get_team(team_id: str):
    return next((team for team in TEAMS if team["id"] == team_id), None)


def get_chat(chat_id: str):
    return next((chat for chat in AI_CHATS if chat["id"] == chat_id), None)


def make_id(prefix: str) -> str:
    return f"{prefix}-{uuid4().hex[:8]}"
