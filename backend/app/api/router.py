"""API router composition."""

from fastapi import APIRouter

from app.api import health, portfolio, programs

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health.router)
api_router.include_router(programs.router)
api_router.include_router(portfolio.router)
