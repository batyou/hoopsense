from hoopsense import domain
from hoopsense.domain.basket import Basket
from hoopsense.domain.game_event import GameEvent
from hoopsense.domain.match import Match
from hoopsense.domain.scoring_rule import THREE_ON_THREE, ScoringRule
from hoopsense.domain.team import Team


def test_team_is_exported_from_domain_package():
    assert domain.Team is Team


def test_game_event_and_basket_are_exported_from_domain_package():
    assert domain.GameEvent is GameEvent
    assert domain.Basket is Basket


def test_scoring_rule_and_three_on_three_are_exported_from_domain_package():
    assert domain.ScoringRule is ScoringRule
    assert domain.THREE_ON_THREE is THREE_ON_THREE


def test_match_is_exported_from_domain_package():
    assert domain.Match is Match
