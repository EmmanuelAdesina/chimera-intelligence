"""Normalized target-scope entity."""
from pydantic import BaseModel
class ScopeAsset(BaseModel):
    id: int | None = None
    program_id: int
    asset_type: str
    value: str
    in_scope: bool = True
    description: str | None = None
