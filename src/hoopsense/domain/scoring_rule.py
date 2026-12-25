"""ScoringRule: the numbers that decide how a match is scored."""

from dataclasses import dataclass


def _is_whole_number(value: object) -> bool:
    """True for a real int. A bool is not accepted, even though Python sees it as an int."""
    return type(value) is int


@dataclass(frozen=True)
class ScoringRule:
    """Scoring numbers of a match.

    Two rules with the same numbers are equal, because a rule is only a set of values.

    Attributes:
        target_score: The score that ends the match. A team that reaches it wins.
        allowed_points: What one basket can be worth, for example (1, 2). Stored sorted
            and without repeats, so the order they are given in does not matter.
    """

    target_score: int
    allowed_points: tuple[int, ...]

    def __post_init__(self) -> None:
        if not _is_whole_number(self.target_score) or self.target_score < 1:
            raise ValueError("Target score must be a whole number, 1 or more.")
        if (
            not isinstance(self.allowed_points, tuple)
            or not self.allowed_points
            or not all(_is_whole_number(p) and p >= 1 for p in self.allowed_points)
        ):
            raise ValueError("Allowed points must be a tuple of whole numbers, 1 or more.")
        # The dataclass is frozen, so a normal assignment is not possible here.
        object.__setattr__(self, "allowed_points", tuple(sorted(set(self.allowed_points))))

    def accepts_points(self, points: int) -> bool:
        """Tell whether a basket worth this many points is allowed by the rule.

        Zero and negative whole numbers simply give False, because this only asks a
        question about a basket. has_won raises for a negative score, because a score
        can never be below zero.
        """
        if not _is_whole_number(points):
            raise ValueError("Points must be a whole number.")
        return points in self.allowed_points

    def has_won(self, score: int) -> bool:
        """Tell whether this score is enough to win the match."""
        if not _is_whole_number(score) or score < 0:
            raise ValueError("Score must be a whole number, 0 or more.")
        return score >= self.target_score


# FIBA 3x3: 1 point inside the arc, 2 points outside it, first to 21 wins.
THREE_ON_THREE = ScoringRule(target_score=21, allowed_points=(1, 2))
