"""Data models for the courier planning system (Phase 1: problem design)."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Parcel:
    """A parcel to be delivered.

    Attributes:
        parcel_id:   unique id, e.g. "P001"
        destination: name of the delivery node in the city graph
        weight:      weight in kg (integer, needed for the DP table)
        priority:    1 (low) .. 5 (urgent)
        deadline:    hours left before the parcel must be delivered
    """
    parcel_id: str
    destination: str
    weight: int
    priority: int
    deadline: int

    @property
    def value(self) -> int:
        """Value used by the knapsack: higher priority and tighter deadline = more valuable."""
        urgency_bonus = max(0, 24 - self.deadline)
        return self.priority * 10 + urgency_bonus
