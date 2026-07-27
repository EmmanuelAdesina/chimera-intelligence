"""ScopeAsset entity — a single normalized in/out-of-scope target."""

from pydantic import BaseModel


class ScopeAsset(BaseModel):
    """A normalized scope asset belonging to a program."""

    id: int | None = None
    program_id: int
    asset_type: str  # domain, wildcard, mobile_app, api, cidr, url, cloud_asset, exclusion
    value: str
    in_scope: bool = True
    description: str | None = None
