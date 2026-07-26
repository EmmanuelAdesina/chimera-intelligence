"""Config package."""
from app.platform.config.interface import Config
from app.platform.config.pydantic_config import PydanticConfig, get_config
__all__ = ["Config", "PydanticConfig", "get_config"]
