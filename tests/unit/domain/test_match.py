import pytest

from hoopsense.domain.match import Match
from hoopsense.domain.scoring_rule import THREE_ON_THREE, ScoringRule
from hoopsense.domain.team import Team


def test_match_keeps_teams_and_uses_three_on_three_by_default():
    hawks, bulls = Team("Hawks", "red"), Team("Bulls", "white")

    match = Match(hawks, bulls)

    assert match.home is hawks
    assert match.away is bulls
    assert match.teams == (hawks, bulls)
    assert match.rule is THREE_ON_THREE


def test_match_accepts_another_rule():
    rule = ScoringRule(target_score=11, allowed_points=(1, 2))

    match = Match(Team("Hawks", "red"), Team("Bulls", "white"), rule)

    assert match.rule is rule


@pytest.mark.parametrize("other", ["Bulls", None])
def test_match_rejects_non_team(other):
    with pytest.raises(ValueError):
        Match(Team("Hawks", "red"), other)


def test_match_rejects_same_team_twice():
    hawks = Team("Hawks", "red")

    with pytest.raises(ValueError):
        Match(hawks, hawks)


def test_match_rejects_non_rule():
    with pytest.raises(ValueError):
        Match(Team("Hawks", "red"), Team("Bulls", "white"), 21)
