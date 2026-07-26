"""Tests for company intelligence."""

import pytest

from app.company import DefaultCompanyIntelligence
from app.platform.contracts.models import Program


@pytest.mark.asyncio
async def test_build_profile() -> None:
    intel = DefaultCompanyIntelligence()
    program = Program(name="Test Corp", platform="h1", url="https://test.com")
    company = await intel.build_profile(program)
    assert company.name == "Test Corp"
