# Chimera V1 — Opportunity Intelligence Platform

Built according to the Chimera Engineering Constitution.

## Architecture

Domain-driven, event-driven, plugin-based platform.

```
chimera/
├── platform/          # Infrastructure (config, events, persistence, cache, logging)
├── opportunity/       # Program collection, scope parsing, ranking, monitoring
├── company/           # Company intelligence profiles
├── memory/            # Historical tracking
├── portfolio/         # Portfolio management
├── notification/      # Multi-channel alerts
├── workers/           # Celery background tasks
└── api/               # FastAPI delivery layer (thin adapter)
```

## Quick Start

```bash
cp .env.example .env
docker-compose up -d db redis
pip install -r requirements.txt -r requirements-dev.txt
cd backend && alembic upgrade head && uvicorn app.main:app --reload
```

## Testing

```bash
pytest backend/tests/ -v
```

## Principles

1. Modular by Default
2. Plug-in Architecture
3. No Cross Dependencies
4. Event Driven
5. Single Responsibility
6. Feature Isolation
7. Domain Driven Design
8. Composition Over Inheritance
9. Configuration Over Hardcoding
10. Independent Testability
11. Hot Swappable
12. Stable Contracts
13. No God Classes
14. Scalability First
15. Observable
16. Drop-in Features
17. Backwards Compatible
18. Platform, Not Application
