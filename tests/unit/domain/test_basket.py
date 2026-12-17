from hoopsense.domain.basket import Basket
from hoopsense.domain.game_event import GameEvent
from hoopsense.domain.player import Player
from hoopsense.domain.team import Team


def test_basket_keeps_team_time_points_and_player():
    team = Team("Hawks", "red")
    ali = Player("Ali", "7")

    basket = Basket(team, 12.5, 2, ali)

    assert basket.team is team
    assert basket.time_s == 12.5
    assert basket.points == 2
    assert basket.player is ali


def test_basket_player_is_optional():
    basket = Basket(Team("Hawks", "red"), 12.5, 1)

    assert basket.player is None


def test_basket_is_a_game_event():
    basket = Basket(Team("Hawks", "red"), 12.5, 1)

    assert isinstance(basket, GameEvent)


def test_basket_points_scored_equals_points():
    basket = Basket(Team("Hawks", "red"), 12.5, 2)

    assert basket.points_scored == 2
