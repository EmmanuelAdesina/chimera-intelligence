"""Cache package."""
from app.platform.cache.interface import Cache
from app.platform.cache.redis import RedisCache
from app.platform.cache.memory import MemoryCache
__all__ = ["Cache", "RedisCache", "MemoryCache"]
