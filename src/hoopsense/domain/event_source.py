"""EventSource: anything that can give events to a match."""

from abc import ABC, abstractmethod

from hoopsense.domain.game_event import GameEvent
from hoopsense.domain.match import Match


class EventSource(ABC):
    """Base class for everything that produces match events.

    A match does not know where its events come from. They can be typed in by hand or
    found in a video, and both work the same way through this class.
    """

    @abstractmethod
    def next_event(self) -> GameEvent | None:
        """Give the next waiting event and remove it, or return None if there is none."""

    def send_to(self, match: Match) -> None:
        """Add all waiting events to the match, one by one.

        If the match rejects an event, only that event is lost. The ones behind it are
        still waiting, and the next call goes on with them.

        Raises:
            ValueError: If it is not a Match, or the match rejects an event.
        """
        if not isinstance(match, Match):
            raise ValueError("Events can only be sent to a Match.")
        while (event := self.next_event()) is not None:
            match.add_event(event)
