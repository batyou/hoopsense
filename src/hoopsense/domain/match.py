"""Match: two teams, a scoring rule and the events recorded between them."""

from hoopsense.domain.basket import Basket
from hoopsense.domain.game_event import GameEvent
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
        self._events: list[GameEvent] = []
        self._check_no_shared_player()

    def _check_no_shared_player(self) -> None:
        """Raise if the same Player object is on both teams.

        A Team cannot see the other team, so this check lives here. Players can still be
        added after the match starts, so add_event runs it again.
        """
        shared = [p for p in self.home.players if p in self.away.players]
        if shared:
            raise ValueError(f"{shared[0].name} cannot play for both teams.")

    @property
    def teams(self) -> tuple[Team, Team]:
        """Both teams, home first."""
        return (self.home, self.away)

    @property
    def events(self) -> tuple[GameEvent, ...]:
        """Events in the order they were added. Read-only."""
        return tuple(self._events)

    def add_event(self, event: GameEvent) -> None:
        """Record an event of this match.

        Raises:
            ValueError: If the match is over, it is not a GameEvent, its team is not
                playing in this match, it is a basket the rule does not allow, or a
                player is now on both teams.
        """
        self._check_no_shared_player()
        if self.is_over:
            raise ValueError("The match is over. No more events can be added.")
        if not isinstance(event, GameEvent):
            raise ValueError("Only a GameEvent can be added to a match.")
        if event.team not in self.teams:
            raise ValueError(f"{event.team.name} is not playing in this match.")
        if isinstance(event, Basket) and not self.rule.accepts_points(event.points):
            raise ValueError(f"A {event.points}-point basket is not allowed by the rule.")
        self._events.append(event)

    def score(self, team: Team) -> int:
        """Total points of a team, from the events added so far."""
        if team not in self.teams:
            raise ValueError("This team is not playing in this match.")
        return sum(event.points_scored for event in self._events if event.team is team)

    @property
    def winner(self) -> Team | None:
        """The team that reached the target score, or None while the match goes on."""
        for team in self.teams:
            if self.rule.has_won(self.score(team)):
                return team
        return None

    @property
    def is_over(self) -> bool:
        """True once a team has won."""
        return self.winner is not None
