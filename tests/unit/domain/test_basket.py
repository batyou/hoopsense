import pytest

from hoopsense.domain.basket import Basket
from hoopsense.domain.game_event import GameEvent
from hoopsense.domain.player import Player
from hoopsense.domain.team import Team


def test_basket_keeps_team_time_points_and_player():
    team = Team("Hawks", "red")
    ali = Player("Ali", "7")
    team.add_player(ali)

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


@pytest.mark.parametrize("points", [1, 2, 3])
def test_basket_accepts_whole_points_from_one(points):
    assert Basket(Team("Hawks", "red"), 12.5, points).points == points


@pytest.mark.parametrize("points", [0, -1, True, 2.0, "2", None])
def test_basket_rejects_points_below_one_or_not_whole(points):
    with pytest.raises(ValueError):
        Basket(Team("Hawks", "red"), 12.5, points)


@pytest.mark.parametrize("player", ["Ali", 7, True])
def test_basket_rejects_player_that_is_not_a_player(player):
    with pytest.raises(ValueError):
        Basket(Team("Hawks", "red"), 12.5, 1, player)


def test_basket_rejects_player_from_another_team():
    hawks = Team("Hawks", "red")
    eagles = Team("Eagles", "blue")
    ali = Player("Ali", "7")
    eagles.add_player(ali)

    with pytest.raises(ValueError):
        Basket(hawks, 12.5, 2, ali)


@pytest.mark.parametrize("time_s", [-1.0, float("nan")])
def test_basket_runs_game_event_time_check(time_s):
    with pytest.raises(ValueError):
        Basket(Team("Hawks", "red"), time_s, 2)
