"""RewardRange value object — bounded monetary reward window."""

from pydantic import BaseModel, model_validator


class RewardRange(BaseModel):
    """A min/max reward window, validated so max >= min."""

    min: float | None = None
    max: float | None = None

    @model_validator(mode="after")
    def _check_bounds(self) -> "RewardRange":
        if self.min is not None and self.max is not None and self.max < self.min:
            raise ValueError("reward max must be >= reward min")
        return self

    @property
    def peak(self) -> float:
        """Highest payout offered (0 when purely a VDP)."""
        return max(self.max or 0.0, self.min or 0.0)

    @property
    def is_monetary(self) -> bool:
        return self.peak > 0.0
