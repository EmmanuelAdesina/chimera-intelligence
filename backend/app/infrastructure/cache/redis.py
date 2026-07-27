"""Redis cache implementation."""

import redis.asyncio as aioredis

from app.infrastructure.cache.interface import Cache
from app.infrastructure.config.interface import Config
from app.infrastructure.logging.structlog_config import get_logger

logger = get_logger(__name__)


class RedisCache:
    """Production cache using Redis."""

    def __init__(self, config: Config) -> None:
        self._client = aioredis.from_url(config.redis_url, encoding="utf-8", decode_responses=True)
        logger.info("cache.redis.initialized")

    async def get(self, key: str) -> str | None:
        return await self._client.get(key)

    async def set(self, key: str, value: str, ttl: int = 0) -> None:
        if ttl > 0:
            await self._client.setex(key, ttl, value)
        else:
            await self._client.set(key, value)

    async def delete(self, key: str) -> None:
        await self._client.delete(key)

    async def ping(self) -> bool:
        try:
            return await self._client.ping()
        except Exception:
            return False

    async def close(self) -> None:
        await self._client.close()
        logger.info("cache.redis.closed")
