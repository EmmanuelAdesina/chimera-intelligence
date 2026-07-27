"""FastAPI dependency injection. Container injected via app state."""

from fastapi import Request

from app.kernel.container import Container


def get_container(request: Request) -> Container:
    """Retrieve the DI container from app state."""
    return request.app.state.container
