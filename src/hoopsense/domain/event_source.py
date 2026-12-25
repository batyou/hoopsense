"""EventSource: anything that can give events to a match."""

from abc import ABC, abstractmethod

from hoopsense.domain.game_event import GameEvent


class EventSource(ABC):
    """Base class for everything that produces match events.

    A match does not know where its events come from. They can be typed in by hand or
    found in a video, and both work the same way through this class.
    """

    @abstractmethod
    def next_event(self) -> GameEvent | None:
        """Give the next waiting event and remove it, or return None if there is none."""
