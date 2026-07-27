"""Persistence infrastructure.

`SessionProvider` is a tech-neutral SPI (no business knowledge). The SQLAlchemy
adapters under `sqlalchemy/repositories/` implement each domain's repository
port by translating between ORM rows and domain entities. ORM models are a
persistence mapping detail and never leak outside this package.
"""

from app.infrastructure.persistence.interface import SessionProvider

__all__ = ["SessionProvider"]
