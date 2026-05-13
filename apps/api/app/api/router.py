from fastapi import APIRouter

from app.api.routes import (
    achievements,
    ai,
    analytics,
    auth,
    directions,
    feed,
    projects,
    roadmap,
    tasks,
    teams,
    users,
)

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(directions.router)
api_router.include_router(roadmap.router)
api_router.include_router(tasks.router)
api_router.include_router(ai.router)
api_router.include_router(teams.router)
api_router.include_router(projects.router)
api_router.include_router(feed.router)
api_router.include_router(achievements.router)
api_router.include_router(analytics.router)
