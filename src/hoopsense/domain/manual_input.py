"""ManualInput: baskets typed in by hand."""

from collections import deque
from dataclasses import replace

from hoopsense.domain.basket import Basket
from hoopsense.domain.event_source import EventSource
from hoopsense.domain.team import Team


class ManualInput(EventSource):
    """Keeps the baskets a person enters until they are sent to a match."""

    def __init__(self) -> None:
        self._waiting: deque[Basket] = deque()

    def add_basket(self, team: Team, time_s: float, points: int, number: str | None = None) -> None:
        """Put a basket at the end of the queue.

        Whether the points are allowed is not checked here. The match knows its rule and
        checks it when the basket is sent.

        Args:
            team: The team that scored.
            time_s: Seconds since the match started.
            points: Points the shot is worth.
            number: Jersey number of the scorer, or None if nobody saw who scored.

        Raises:
            ValueError: If the values cannot make a Basket, or nobody on the team wears
                this number. Nothing is added then.
        """
        basket = Basket(team, time_s, points)
        if number is not None:
            player = team.player_by_number(number)
            if player is None:
                raise ValueError(f"{team.name} has no player with number {number}.")
            basket = replace(basket, player=player)
        self._waiting.append(basket)

    def next_event(self) -> Basket | None:
        """Give the basket that was entered first and remove it, or None if none is left."""
        return self._waiting.popleft() if self._waiting else None
