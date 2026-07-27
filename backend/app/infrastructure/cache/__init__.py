"""Cache adapters."""

from app.infrastructure.cache.interface import Cache
from app.infrastructure.cache.redis import RedisCache
from app.infrastructure.cache.memory import MemoryCache

__all__ = ["Cache", "RedisCache", "MemoryCache"]
