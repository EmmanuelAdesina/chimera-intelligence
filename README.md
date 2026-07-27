# Chimera V1 — Opportunity Intelligence Platform

Built according to the Chimera Engineering Constitution: domain-driven,
event-driven, plugin-based, and **architecture-enforced in CI**.

## Architecture

Dependencies point **inward**. `domain` is pure and depends on nothing but
shared contracts. `infrastructure` is boring and technology-only. `kernel` is a
stateless composition root. The API and workers are thin adapters.

```
backend/app/
├── kernel/              # Stateless orchestration: DI, registry, lifecycle,
│                        # dispatcher, capability read-cache. NO business state.
│   ├── container.py        composition root (wires every layer)
│   ├── registry/           module registry + entry-point plugin loader
│   ├── capability/         CapabilityProvider + in-memory immutable cache
│   └── dispatcher.py       command/query bus
│
├── application/         # Use-case orchestration — grows horizontally, never
│                        # into a god file. ONE use case per file.
│   ├── commands/           collect_programs, detect_scope_changes, enrich_company,
│   │                       ingest_observation, record_evidence, publish_knowledge
│   ├── queries/            get_program, search_company, get_knowledge, ...
│   ├── handlers/           one event handler per file
│   └── services/           shared default implementations of domain ports
│
├── domain/              # Pure domain model. ONE entity per file.
│   ├── shared/             cross-cutting value objects (Identifier, Timestamp)
│   ├── opportunity/        entities/ value_objects/ services/ contracts/
│   ├── company/            entities (company, product, disclosure_policy, ...)
│   ├── history/            immutable facts over time (renamed from `memory`)
│   ├── evidence/           citable observations
│   ├── knowledge/          THE HEART — all domains contribute facts here
│   ├── insights/           derived conclusions read from knowledge
│   ├── recommendations/    actionable advice derived from insights
│   ├── capabilities/       persisted feature-toggle state (publishes snapshots)
│   └── portfolio/          operator's tracked programs
│
├── collectors/          # Drop-in plugin family (drop package, register, restart)
├── notification/        # Hot-swappable; deletable without touching any domain
│
├── infrastructure/      # BORING technology adapters only: SQLAlchemy, Redis,
│                        # Neo4j, OpenSearch, Celery, event bus. No business rules.
│   ├── config/ logging/ events/ cache/ messaging/
│   └── persistence/
│       ├── sqlalchemy/repositories/   one ORM adapter per aggregate
│       ├── neo4j/                     graph store for the knowledge graph
│       └── opensearch/                full-text search index
│
├── contracts/           # ONLY truly global contracts: Event envelope, EventBus
│                        # port, capability snapshot, collector/notifier ports.
│                        # Business contracts live in domain/<x>/contracts/.
│
├── api/                 # Thin FastAPI delivery adapter
└── workers/             # Celery tasks + worker-local capability cache sync
```

### The pipeline — knowledge is the heart

```
Collectors -> Company -> Opportunity -> History -> Evidence
                                                -> Knowledge -> Insights -> Recommendations
```

Knowledge is not "another domain". Every domain contributes evidence and facts
into the knowledge graph; insights and recommendations are derived from it.

### The capability pattern (kernel stays stateless)

The `capabilities` **domain** owns persisted activation state and publishes a
`CapabilitySnapshot` on the bus. The **kernel** owns only a read-optimized,
in-memory, immutable cache that refreshes from those events — so runtime
capability checks are **O(1)** with **no database calls** and **no dependency
from the kernel to a business domain**. Workers each keep their own cache and
refresh from the same events, so the pattern scales to thousands of workers.

### Modularity test

Can you delete `notification/` and replace it without touching `company`,
`opportunity`, or `knowledge`? **Yes** — the application layer depends only on
the global `Notifier` / `NotifierRegistryPort` contracts in `contracts/`, never
on the `notification` package itself. Same for `collectors/`.

## Architecture is enforced in CI

`scripts/validate_architecture.py` (run in `.github/workflows/architecture.yml`)
blocks PRs that violate the Constitution:

- **Dependency direction** — `domain` may not import infrastructure/application;
  `infrastructure` may not import application/kernel; the kernel's capability
  module may not import the `capabilities` domain.
- **Max file size** — no module over 500 lines (no god files).
- **Domain contracts** — every business domain must expose a `contracts/` package.
- **No circular dependencies** between layers.

```bash
python scripts/validate_architecture.py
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
pytest backend/tests/ -q
```

## Principles

Modular by default · Plug-in architecture · No cross dependencies · Event driven
· Single responsibility · Feature isolation · Domain driven design · Composition
over inheritance · Configuration over hardcoding · Independent testability · Hot
swappable · Stable contracts · No god classes · Scalability first · Observable ·
Drop-in features · Backwards compatible · Platform, not application.
