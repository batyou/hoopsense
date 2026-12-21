"""Match: two teams, a scoring rule and the events recorded between them."""

from hoopsense.domain.scoring_rule import THREE_ON_THREE, ScoringRule
from hoopsense.domain.team import Team


class Match:
    """A match between two teams.

    The match is the only place that sees both teams, so it is the one that checks
    things a single team cannot check.

    Attributes:
        home: The first team.
        away: The second team.
        rule: How baskets are scored and when the match ends.
    """

    def __init__(self, home: Team, away: Team, rule: ScoringRule = THREE_ON_THREE) -> None:
        if not isinstance(home, Team) or not isinstance(away, Team):
            raise ValueError("Both sides of a match must be a Team.")
        if home is away:
            raise ValueError("A team cannot play against itself.")
        if not isinstance(rule, ScoringRule):
            raise ValueError("Match rule must be a ScoringRule.")
        self.home = home
        self.away = away
        self.rule = rule

    @property
    def teams(self) -> tuple[Team, Team]:
        """Both teams, home first."""
        return (self.home, self.away)
