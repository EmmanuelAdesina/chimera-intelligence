"""Integration tests for API routes, company intelligence, and portfolio manager."""

import pytest
from fastapi.testclient import TestClient
from backend.app.main import create_app
from backend.app.config.settings import Settings
from backend.app.database.base import Base
from backend.app.database.session import build_engine, build_session_factory
from backend.app.company_intelligence.company_profile import CompanyProfileManager
from backend.app.company_intelligence.technology_mapper import TechnologyMapper
from backend.app.company_intelligence.report_context import ReportContextBuilder
from backend.app.workers.notification_worker import NotificationWorker
import asyncio


@pytest.fixture
def client() -> TestClient:
    """Create test client for FastAPI application with lifespan context and initialized tables."""
    settings = Settings(environment="test", database_url="sqlite+aiosqlite:///:memory:")
    app = create_app(settings)

    engine = build_engine(settings)
    session_factory = build_session_factory(engine)

    async def init_db():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    asyncio.run(init_db())

    with TestClient(app) as test_client:
        app.state.database_engine = engine
        app.state.session_factory = session_factory
        yield test_client

    asyncio.run(engine.dispose())


def test_dashboard_summary_endpoint(client: TestClient) -> None:
    """Test dashboard summary endpoint."""
    response = client.get("/api/v1/dashboard/summary")
    assert response.status_code == 200
    data = response.json()
    assert "total_programs" in data
    assert "top_targets_today" in data


def test_company_intelligence_modules() -> None:
    """Test company intelligence profile, tech mapper, and report context."""
    profile = CompanyProfileManager.build_profile({
        "name": "TestCorp",
        "industry": "Cybersecurity",
        "technologies": ["Python", "React", "Kubernetes"],
    })
    assert profile["name"] == "TestCorp"
    assert "Python" in profile["technologies"]

    categorized = TechnologyMapper.categorize_technologies(["Python", "React", "Kubernetes", "PostgreSQL"])
    assert "Python" in categorized["languages"]
    assert "React" in categorized["frameworks"]
    assert "Kubernetes" in categorized["infrastructure"]
    assert "PostgreSQL" in categorized["databases"]

    context = ReportContextBuilder.build_context("TestCorp", ["Python"], {"disclosure": "coordinated"})
    assert context["company"] == "TestCorp"
    assert context["context_ready"] is True


def test_notification_formatting() -> None:
    """Test notification message formatting."""
    msg = NotificationWorker.format_alert("Example Program", "Example Corp", 15000.0, 95.0, ["Large API scope", "Recently launched"])
    assert "CHIMERA ALERT" in msg
    assert "Example Corp" in msg
    assert "$15,000+" in msg
    assert "95/100" in msg
    assert "Large API scope" in msg
