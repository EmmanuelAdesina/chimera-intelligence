# Chimera Intelligence — Project Chimera V1

Project Chimera V1 is a scalable **Opportunity Intelligence Engine** designed to elevate security research by operating at scale across thousands of authorized bug bounty programs.

V1 is **NOT** an autonomous vulnerability exploitation system. It is the intelligence layer that enables researchers to monitor programs, understand scope and rules, analyze opportunity value, and receive recommendations for the highest-value research targets.

---

## Architecture & Module Specification

Chimera is structured into independent modular subsystems:

1. **Opportunity Engine** (`backend/app/opportunity_engine/`)
   - **Collectors**: Plugin architecture (`BaseCollector`) implementing live/mock collectors for **HackerOne**, **Bugcrowd**, **Intigriti**, and **YesWeHack**.
   - **Parser Engine**: `ScopeParser` normalizes disparate platform scope formats into structured target assets (domains, mobile apps, APIs, IP ranges, and exclusions).
   - **Monitoring & Change Detection**: `ChangeDetector` identifies additions, removals, and modifications in program assets across collection cycles.
   - **Ranking Engine**: Composite opportunity scoring algorithm factoring in:
     $$\text{Opportunity Score} = \text{Reward Potential} + \text{Scope Size} + \text{Program Activity} + \text{Technology Interest} + \text{Newness} - \text{Competition} - \text{Restrictions}$$

2. **Company Intelligence** (`backend/app/company_intelligence/`)
   - Company profile manager, technology stack mapper (`TechnologyMapper`), and report context builder (`ReportContextBuilder`).

3. **Intelligence Memory Layer** (`backend/app/memory/`)
   - Historical tracking (`ProgramSnapshot`) and research audit logs (`ResearchHistoryEntry`).

4. **Background Workers & Automation** (`backend/app/workers/`)
   - Collector workers, ranking workers, and notification workers supporting Telegram, Discord, Email, and WhatsApp dispatch.

5. **Portfolio & Dashboard UI** (`frontend/`)
   - Real-time dashboard and portfolio manager (`active_programs`, `watchlist`, `completed_programs`, and `research_history`).

---

## Getting Started

### Local Development

1. Install dependencies in a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install --upgrade pip
   pip install -e ".[dev]"
   ```

2. Run tests:
   ```bash
   pytest
   ```

3. Start the FastAPI application:
   ```bash
   uvicorn backend.app.main:app --reload --port 8000
   ```

4. Open the Dashboard UI:
   Navigate to `http://localhost:8000/` in your browser.

### Docker Deployment

```bash
docker compose up --build
```

---

## API Endpoints

- **Dashboard Summary**: `GET /api/v1/dashboard/summary`
- **Programs**: `GET /api/v1/programs/`, `POST /api/v1/programs/collect`, `GET /api/v1/programs/{id}`
- **Opportunity Recommendations**: `GET /api/v1/ranking/recommendations`
- **Portfolio Management**: `GET /api/v1/portfolio/`, `POST /api/v1/portfolio/`
- **Notifications**: `POST /api/v1/notifications/send`
- **Health Checks**: `GET /api/v1/health/live`, `GET /api/v1/health/ready`
