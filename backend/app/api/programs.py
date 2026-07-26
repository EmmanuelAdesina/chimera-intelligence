<<<<<<< HEAD
"""Program API endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List, Optional

from backend.app.database.session import get_database_session_from_request
from backend.app.models.program import Program
from backend.app.models.scope import Scope
from backend.app.models.company import CompanyIntelligence
from backend.app.models.ranking import Ranking
from backend.app.workers.collector_worker import CollectorWorker
from backend.app.workers.ranking_worker import RankingWorker
from backend.app.opportunity_engine.parser.program_parser import ProgramParser

router = APIRouter(prefix="/programs", tags=["programs"])


@router.get("/", summary="List all bug bounty programs")
async def list_programs(
    platform: Optional[str] = None,
    status_filter: Optional[str] = None,
    session: AsyncSession = Depends(get_database_session_from_request),
) -> List[dict]:
    """Retrieve all monitored programs."""
    query = select(Program)
    if platform:
        query = query.where(Program.platform == platform)
    if status_filter:
        query = query.where(Program.status == status_filter)

    result = await session.execute(query)
    programs = result.scalars().all()

    output = []
    for p in programs:
        output.append({
            "id": p.id,
            "name": p.name,
            "platform": p.platform,
            "url": p.url,
            "status": p.status,
            "reward_min": p.reward_min,
            "reward_max": p.reward_max,
            "automation_policy": p.automation_policy,
            "last_updated": p.last_updated.isoformat() if p.last_updated else None,
        })
    return output


@router.post("/collect", summary="Trigger manual program data collection cycle")
async def trigger_collection(
    session: AsyncSession = Depends(get_database_session_from_request),
) -> dict:
    """Run collector workers across platforms, parse scope, compute ranking, and persist."""
    raw_programs = await CollectorWorker.run_collection_cycle()
    saved_count = 0

    for raw in raw_programs:
        parsed = ProgramParser.parse(raw)
        name = parsed["name"]

        # Check existing
        stmt = select(Program).where(Program.name == name)
        res = await session.execute(stmt)
        prog = res.scalars().first()

        if not prog:
            prog = Program(
                name=name,
                platform=parsed["platform"],
                url=parsed["url"],
                status=parsed["status"],
                reward_min=parsed["reward_min"],
                reward_max=parsed["reward_max"],
                automation_policy=parsed["automation_policy"],
            )
            session.add(prog)
            await session.commit()
            await session.refresh(prog)

            # Add scopes
            for sc in parsed["scopes"]:
                scope_item = Scope(
                    program_id=prog.id,
                    asset_type=sc["asset_type"],
                    value=sc["value"],
                    in_scope=sc["in_scope"],
                )
                session.add(scope_item)

            # Add Company Intelligence
            comp_data = parsed.get("company", {})
            comp = CompanyIntelligence(
                program_id=prog.id,
                name=comp_data.get("name", name),
                industry=comp_data.get("industry"),
                products=comp_data.get("products", []),
                technologies=comp_data.get("technologies", []),
                security_contact=comp_data.get("security_contact"),
                report_preferences=comp_data.get("report_preferences", {}),
            )
            session.add(comp)
            await session.commit()

            # Calculate and save ranking
            ranking_res = RankingWorker.process_ranking(parsed, comp_data, parsed["scopes"], parsed["automation_policy"])
            ranking_item = Ranking(
                program_id=prog.id,
                score=ranking_res["score"],
                reasons=ranking_res["reason"],
                factors=ranking_res["factors"],
            )
            session.add(ranking_item)
            await session.commit()
            saved_count += 1

    return {"status": "success", "collected": len(raw_programs), "new_saved": saved_count}


@router.get("/{program_id}", summary="Get program details with scopes and intelligence")
async def get_program_detail(
    program_id: int,
    session: AsyncSession = Depends(get_database_session_from_request),
) -> dict:
    """Retrieve full program record including normalized scope, company intelligence, and ranking."""
    stmt = select(Program).where(Program.id == program_id)
    res = await session.execute(stmt)
    prog = res.scalars().first()
    if not prog:
        raise HTTPException(status_code=404, detail="Program not found")

    # Load scopes, company, ranking
    await session.refresh(prog, ["scopes", "company", "ranking"])

    return {
        "id": prog.id,
        "name": prog.name,
        "platform": prog.platform,
        "url": prog.url,
        "status": prog.status,
        "reward_min": prog.reward_min,
        "reward_max": prog.reward_max,
        "automation_policy": prog.automation_policy,
        "scopes": [{"id": s.id, "asset_type": s.asset_type, "value": s.value, "in_scope": s.in_scope} for s in prog.scopes],
        "company": {
            "name": prog.company.name if prog.company else None,
            "industry": prog.company.industry if prog.company else None,
            "products": prog.company.products if prog.company else [],
            "technologies": prog.company.technologies if prog.company else [],
            "security_contact": prog.company.security_contact if prog.company else None,
            "report_preferences": prog.company.report_preferences if prog.company else {},
        },
        "ranking": {
            "score": prog.ranking.score if prog.ranking else 0.0,
            "reasons": prog.ranking.reasons if prog.ranking else [],
            "factors": prog.ranking.factors if prog.ranking else {},
        } if prog.ranking else None,
    }
=======
"""Program CRUD endpoints.

Not yet implemented — lands in Milestone 2 (Collectors), alongside the Program model and collector-driven storage.
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
