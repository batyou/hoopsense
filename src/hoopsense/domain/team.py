"""Team: a named group of players who wear the same jersey color."""

from dataclasses import dataclass, field

from hoopsense.domain.player import Player


@dataclass(eq=False)
class Team:
    """A basketball team.

    Attributes:
        name: Display name of the team.
        jersey_color: Color of the jerseys, used to tell the teams apart.
    """

    name: str
    jersey_color: str
    _players: list[Player] = field(default_factory=list, init=False, repr=False)

    def __post_init__(self) -> None:
        for label, value in (("name", self.name), ("jersey color", self.jersey_color)):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Team {label} must be non-blank text.")

    @property
    def players(self) -> tuple[Player, ...]:
        """Players in the order they were added. Read-only."""
        return tuple(self._players)

    def add_player(self, player: Player) -> None:
        """Add a player to the team.

        Raises:
            ValueError: If the player or their jersey number is already on the team.
        """
        if player in self._players:
            raise ValueError(f"{player.name} is already on the team.")
        if player.number is not None and any(p.number == player.number for p in self._players):
            raise ValueError(f"Jersey number {player.number} is already taken.")
        self._players.append(player)
