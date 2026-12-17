"""Basket: a made shot that adds points to a team."""

from dataclasses import dataclass

from hoopsense.domain.game_event import GameEvent
from hoopsense.domain.player import Player


@dataclass(frozen=True, eq=False)
class Basket(GameEvent):
    """A made shot.

    Attributes:
        points: Points the shot is worth.
        player: Who scored. It can be None, because the camera cannot always tell.
    """

    points: int
    player: Player | None = None

    @property
    def points_scored(self) -> int:
        return self.points
