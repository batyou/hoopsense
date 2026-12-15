"""Player: a person who plays for a team."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Player:
    """A basketball player.

    Attributes:
        name: Display name of the player.
        number: Jersey number, if it is known.
    """

    name: str
    number: int | None = None
