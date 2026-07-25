"""Versioned HTTP API router composition."""

from fastapi import APIRouter

from backend.app.api.health import router as health_router
from backend.app.api.programs import router as programs_router
from backend.app.api.ranking import router as ranking_router
from backend.app.api.portfolio import router as portfolio_router
from backend.app.api.notifications import router as notifications_router
from backend.app.api.dashboard import router as dashboard_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health_router)
api_router.include_router(programs_router)
api_router.include_router(ranking_router)
api_router.include_router(portfolio_router)
api_router.include_router(notifications_router)
api_router.include_router(dashboard_router)
