"""Team: a named group of players who wear the same jersey color."""

from dataclasses import dataclass, field

from hoopsense.domain.player import Player


@dataclass(frozen=True, eq=False)
class Team:
    """A basketball team.

    The name and the jersey color are stored without spaces at the start or end,
    and cannot be changed later. Players can still be added with add_player.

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
        # The dataclass is frozen, so a normal assignment is not possible here.
        object.__setattr__(self, "name", self.name.strip())
        object.__setattr__(self, "jersey_color", self.jersey_color.strip())

    @property
    def players(self) -> tuple[Player, ...]:
        """Players in the order they were added. Read-only."""
        return tuple(self._players)

    def add_player(self, player: Player) -> None:
        """Add a player to the team.

        The team only checks its own roster. The same Player object can be added to two
        different teams, because a team does not know about other teams. The match is
        the place that will check this.

        Raises:
            ValueError: If it is not a Player, or the player or their jersey number is
                already on the team.
        """
        if not isinstance(player, Player):
            raise ValueError("Only a Player can be added to a team.")
        if player in self._players:
            raise ValueError(f"{player.name} is already on the team.")
        if player.number is not None and any(p.number == player.number for p in self._players):
            raise ValueError(f"Jersey number {player.number} is already taken.")
        self._players.append(player)

    def player_by_number(self, number: str) -> Player | None:
        """Find the player who wears this jersey number, or None if nobody does.

        Raises:
            ValueError: If the number is not text. Without this check, None would match
                a player who has no number.
        """
        if not isinstance(number, str):
            raise ValueError("Jersey number to look up must be text.")
        for player in self._players:
            if player.number == number:
                return player
        return None
