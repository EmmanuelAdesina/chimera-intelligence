"""Redis client lifecycle helpers."""

from redis.asyncio import Redis

from backend.app.config.settings import Settings


def build_redis_client(settings: Settings) -> Redis:
    """Build a Redis client; connectivity is checked by readiness, not at import time."""
    return Redis.from_url(str(settings.redis_url), encoding="utf-8", decode_responses=True)
