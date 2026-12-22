"""Basket: a made shot that adds points to a team."""

from dataclasses import dataclass

from hoopsense.domain.game_event import GameEvent
from hoopsense.domain.player import Player


@dataclass(frozen=True, eq=False)
class Basket(GameEvent):
    """A made shot.

    Attributes:
        points: Points the shot is worth, 1 or more. Which values are allowed is
            decided by the match's ScoringRule, not here.
        player: Who scored, and on the scoring team. It can be None, because the camera
            cannot always tell.
    """

    points: int
    player: Player | None = None

    def __post_init__(self) -> None:
        super().__post_init__()
        if type(self.points) is not int or self.points < 1:
            raise ValueError("Basket points must be a whole number, 1 or more.")
        if self.player is not None:
            if not isinstance(self.player, Player):
                raise ValueError("Basket player must be a Player or None.")
            if self.player not in self.team.players:
                raise ValueError("Basket player must be on the team that scored.")

    @property
    def points_scored(self) -> int:
        return self.points
