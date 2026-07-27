"""API router composition."""

from fastapi import APIRouter

from app.api import capabilities, health, knowledge, portfolio, programs

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health.router)
api_router.include_router(programs.router)
api_router.include_router(portfolio.router)
api_router.include_router(knowledge.router)
api_router.include_router(capabilities.router)
