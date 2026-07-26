"""Events package."""
from app.platform.events.interface import EventBus, Handler
from app.platform.events.local import LocalEventBus
__all__ = ["EventBus", "Handler", "LocalEventBus"]
