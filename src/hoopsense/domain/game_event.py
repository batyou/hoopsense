"""GameEvent: something that happens during a match."""

import math
from abc import ABC, abstractmethod
from dataclasses import dataclass

from hoopsense.domain.team import Team


@dataclass(frozen=True, eq=False)
class GameEvent(ABC):
    """Base class for everything that is recorded during a match.

    Attributes:
        team: The team the event belongs to.
        time_s: Seconds since the match started.
    """

    team: Team
    time_s: float

    def __post_init__(self) -> None:
        if not isinstance(self.team, Team):
            raise ValueError("Event team must be a Team.")
        is_number = isinstance(self.time_s, int | float) and not isinstance(self.time_s, bool)
        if not is_number or not math.isfinite(self.time_s) or self.time_s < 0:
            raise ValueError("Event time must be a finite number of seconds, 0 or more.")

    @property
    @abstractmethod
    def points_scored(self) -> int:
        """Points this event adds to the team's score."""
