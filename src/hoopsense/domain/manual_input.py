"""ManualInput: baskets typed in by hand."""

from collections import deque

from hoopsense.domain.basket import Basket
from hoopsense.domain.event_source import EventSource
from hoopsense.domain.team import Team


class ManualInput(EventSource):
    """Keeps the baskets a person enters until they are sent to a match."""

    def __init__(self) -> None:
        self._waiting: deque[Basket] = deque()

    def add_basket(self, team: Team, time_s: float, points: int) -> None:
        """Put a basket at the end of the queue.

        Whether the points are allowed is not checked here. The match knows its rule and
        checks it when the basket is sent.

        Raises:
            ValueError: If the values cannot make a Basket. Nothing is added then.
        """
        self._waiting.append(Basket(team, time_s, points))

    def next_event(self) -> Basket | None:
        """Give the basket that was entered first and remove it, or None if none is left."""
        return self._waiting.popleft() if self._waiting else None
