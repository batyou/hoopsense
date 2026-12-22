from hoopsense import domain
from hoopsense.domain.basket import Basket
from hoopsense.domain.game_event import GameEvent
from hoopsense.domain.team import Team


def test_team_is_exported_from_domain_package():
    assert domain.Team is Team


def test_game_event_and_basket_are_exported_from_domain_package():
    assert domain.GameEvent is GameEvent
    assert domain.Basket is Basket
