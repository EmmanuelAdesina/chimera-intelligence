"""Query: fetch a program (and its ranking) by id."""

from typing import Any

from app.domain.opportunity.contracts.repository import ProgramRepository, RankingRepository
from app.domain.opportunity.entities.program import Program


async def run(
    program_repo: ProgramRepository,
    ranking_repo: RankingRepository,
    program_id: int,
    **_: Any,
) -> dict[str, Any]:
    program = await program_repo.get_program(program_id)
    ranking = await ranking_repo.get_ranking_for_program(program_id)
    return {"program": program, "ranking": ranking}
