"""Events package."""
from app.infrastructure.events.interface import EventBus, Handler
from app.infrastructure.events.local import LocalEventBus
__all__ = ["EventBus", "Handler", "LocalEventBus"]
