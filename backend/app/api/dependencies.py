"""FastAPI dependency injection.

Principle 3: No cross dependencies. Container injected via FastAPI Depends.
"""

from fastapi import Request

from app.platform.container import Container


def get_container(request: Request) -> Container:
    """Retrieve the DI container from app state."""
    return request.app.state.container
