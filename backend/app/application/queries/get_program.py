"""Retrieve a program without exposing persistence to delivery adapters."""
from app.domain.entities import Program
async def get_program(container: object, program_id: int) -> Program | None:
    return await container.persistence.get_program(program_id)
