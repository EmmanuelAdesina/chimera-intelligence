<<<<<<< HEAD
"""Base collector plugin architecture."""

from abc import ABC, abstractmethod
from typing import Any, Dict, List


class Collector(ABC):
    """Abstract base class for all platform collectors."""

    platform_name: str = "base"

    @abstractmethod
    async def collect(self) -> List[Dict[str, Any]]:
        """Fetch raw program data from the platform."""
        pass

    @abstractmethod
    def normalize(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """Convert platform-specific raw data into Chimera's unified format."""
        pass
=======
"""BaseCollector — the interface every platform collector implements (collect + normalize).

Not yet implemented — lands in Milestone 2 (Collectors).
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
