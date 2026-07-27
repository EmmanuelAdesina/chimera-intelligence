# Chimera V1 — Opportunity Intelligence Platform

Built according to the Chimera Engineering Constitution.

## Architecture

Domain-driven, event-driven, plugin-based platform.

```text
backend/app/
├── kernel/            # Stateless module/DI/lifecycle/capability orchestration
├── infrastructure/    # Technical adapters only (SQLAlchemy, Redis, events, logging)
├── domain/entities/   # One entity or value object per file
├── application/       # Horizontally split commands, queries, and handlers
├── company/           # Company domain and its public contracts
├── opportunity/       # Opportunity domain and its public contracts
├── history/           # Immutable facts observed over time
├── knowledge/         # Evidence → knowledge → insights → recommendations
├── capabilities/      # Persisted feature activation state
└── api/               # Thin FastAPI delivery adapter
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


## Architecture enforcement

`python scripts/validate_architecture.py` runs in CI. It rejects prohibited dependency directions and Python modules over 500 lines. The kernel has no dependency on `capabilities`; it exposes an in-memory copy-on-write `CapabilityRegistry`, while the capabilities domain supplies event-driven snapshots. Runtime capability checks are O(1) and do not call a database.

Legacy `app.platform` and `app.memory` imports are temporary compatibility shims only. New code must use `infrastructure`, `kernel`, and `history`.
