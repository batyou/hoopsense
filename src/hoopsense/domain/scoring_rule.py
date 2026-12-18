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
    """

    target_score: int

    def __post_init__(self) -> None:
        if not _is_whole_number(self.target_score) or self.target_score < 1:
            raise ValueError("Target score must be a whole number, 1 or more.")

    def has_won(self, score: int) -> bool:
        """Tell whether this score is enough to win the match."""
        if not _is_whole_number(score) or score < 0:
            raise ValueError("Score must be a whole number, 0 or more.")
        return score >= self.target_score
