"""Player: a person who plays for a team."""

from dataclasses import dataclass

# FIBA treats "0" and "00" as different numbers, so numbers are stored as text.
VALID_JERSEY_NUMBERS = frozenset({"0", "00"} | {str(n) for n in range(1, 100)})


@dataclass(frozen=True, eq=False)
class Player:
    """A basketball player.

    Each instance is a separate person: two players with the same name are not equal.

    Attributes:
        name: Display name of the player. Stored without spaces at the start or end.
        number: Jersey number as text ("0", "00" or "1"-"99"), if it is known.
    """

    name: str
    number: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Player name must be non-blank text.")
        if self.number is not None and (
            not isinstance(self.number, str) or self.number not in VALID_JERSEY_NUMBERS
        ):
            raise ValueError('Jersey number must be "0", "00" or "1"-"99".')
        # The dataclass is frozen, so a normal assignment is not possible here.
        object.__setattr__(self, "name", self.name.strip())
