import pytest

from hoopsense.domain.basket import Basket
from hoopsense.domain.match import Match
from hoopsense.domain.player import Player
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
    with pytest.raises(ValueError):
        Match(other, Team("Hawks", "red"))


@pytest.mark.parametrize("name", ["home", "away", "rule"])
def test_match_setup_is_read_only(name):
    match = Match(Team("Hawks", "red"), Team("Bulls", "white"))

    with pytest.raises(AttributeError):
        setattr(match, name, None)


def test_match_rejects_same_team_twice():
    hawks = Team("Hawks", "red")

    with pytest.raises(ValueError):
        Match(hawks, hawks)


def test_match_rejects_non_rule():
    with pytest.raises(ValueError):
        Match(Team("Hawks", "red"), Team("Bulls", "white"), 21)


def make_match():
    hawks, bulls = Team("Hawks", "red"), Team("Bulls", "white")
    return Match(hawks, bulls), hawks, bulls


def test_new_match_has_no_events_and_zero_score():
    match, hawks, bulls = make_match()

    assert match.events == ()
    assert match.score(hawks) == 0
    assert match.score(bulls) == 0


def test_baskets_add_up_for_each_team():
    match, hawks, bulls = make_match()

    match.add_event(Basket(hawks, 10.0, 2))
    match.add_event(Basket(bulls, 20.0, 1))
    match.add_event(Basket(hawks, 30.0, 1))

    assert match.score(hawks) == 3
    assert match.score(bulls) == 1
    assert len(match.events) == 3


def test_events_keep_their_order():
    match, hawks, bulls = make_match()
    first, second = Basket(bulls, 5.0, 1), Basket(hawks, 8.0, 2)

    match.add_event(first)
    match.add_event(second)

    assert match.events == (first, second)


def test_add_event_rejects_non_event():
    match, _, _ = make_match()

    with pytest.raises(ValueError):
        match.add_event("2 points")


def test_add_event_rejects_team_outside_the_match():
    match, _, _ = make_match()

    with pytest.raises(ValueError):
        match.add_event(Basket(Team("Lakers", "gold"), 10.0, 2))


@pytest.mark.parametrize("team", [Team("Lakers", "gold"), "Hawks"])
def test_score_rejects_team_outside_the_match(team):
    match, _, _ = make_match()

    with pytest.raises(ValueError):
        match.score(team)


def short_match():
    """A match to 3 points, so tests need only a few baskets."""
    hawks, bulls = Team("Hawks", "red"), Team("Bulls", "white")
    rule = ScoringRule(target_score=3, allowed_points=(1, 2))
    return Match(hawks, bulls, rule), hawks, bulls


def test_new_match_is_not_over():
    match, _, _ = short_match()

    assert match.winner is None
    assert not match.is_over


def test_team_that_reaches_target_wins():
    match, hawks, bulls = short_match()

    match.add_event(Basket(hawks, 10.0, 2))
    match.add_event(Basket(bulls, 20.0, 2))
    match.add_event(Basket(bulls, 30.0, 1))

    assert match.winner is bulls
    assert match.is_over


def test_going_past_target_still_wins():
    match, hawks, _ = short_match()

    match.add_event(Basket(hawks, 10.0, 2))
    match.add_event(Basket(hawks, 20.0, 2))

    assert match.score(hawks) == 4
    assert match.winner is hawks


def test_no_event_is_accepted_after_the_match_is_over():
    match, hawks, bulls = short_match()
    match.add_event(Basket(hawks, 10.0, 2))
    match.add_event(Basket(hawks, 20.0, 1))

    with pytest.raises(ValueError):
        match.add_event(Basket(bulls, 30.0, 1))

    assert match.score(bulls) == 0


def test_three_on_three_ends_at_21():
    match, hawks, _ = make_match()

    for second in range(10):
        match.add_event(Basket(hawks, float(second), 2))
    assert not match.is_over

    match.add_event(Basket(hawks, 10.0, 1))
    assert match.score(hawks) == 21
    assert match.winner is hawks


def test_basket_points_must_be_allowed_by_the_rule():
    hawks, bulls = Team("Hawks", "red"), Team("Bulls", "white")
    match = Match(hawks, bulls, ScoringRule(target_score=21, allowed_points=(2,)))

    with pytest.raises(ValueError):
        match.add_event(Basket(hawks, 10.0, 1))

    assert match.events == ()


def test_three_on_three_rejects_a_3_point_basket():
    match, hawks, _ = make_match()

    with pytest.raises(ValueError):
        match.add_event(Basket(hawks, 10.0, 3))

    assert match.score(hawks) == 0


def test_rule_with_3_points_accepts_a_3_point_basket():
    hawks, bulls = Team("Hawks", "red"), Team("Bulls", "white")
    match = Match(hawks, bulls, ScoringRule(target_score=21, allowed_points=(1, 2, 3)))

    match.add_event(Basket(hawks, 10.0, 3))

    assert match.score(hawks) == 3


def test_match_rejects_player_on_both_teams():
    hawks, bulls = Team("Hawks", "red"), Team("Bulls", "white")
    ali = Player("Ali", "7")
    hawks.add_player(ali)
    bulls.add_player(ali)

    with pytest.raises(ValueError):
        Match(hawks, bulls)


def test_add_event_rejects_player_added_to_both_teams_later():
    match, hawks, bulls = make_match()
    ali = Player("Ali", "7")
    hawks.add_player(ali)
    bulls.add_player(ali)

    with pytest.raises(ValueError):
        match.add_event(Basket(hawks, 10.0, 2, ali))


def test_basket_cannot_be_given_to_a_player_of_the_other_team():
    _, hawks, bulls = make_match()
    veli = Player("Veli", "4")
    bulls.add_player(veli)

    # Basket itself rejects this, so the event never reaches the match.
    with pytest.raises(ValueError):
        Basket(hawks, 10.0, 2, veli)
