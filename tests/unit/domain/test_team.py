import pytest

from hoopsense.domain.player import Player
from hoopsense.domain.team import Team


def test_new_team_has_name_color_and_no_players():
    team = Team("Hawks", "red")

    assert team.name == "Hawks"
    assert team.jersey_color == "red"
    assert team.players == ()


@pytest.mark.parametrize(
    ("name", "color"), [("", "red"), (None, "red"), ("Hawks", "  "), ("Hawks", None)]
)
def test_team_rejects_blank_name_or_color(name, color):
    with pytest.raises(ValueError):
        Team(name, color)


def test_add_player_keeps_order():
    team = Team("Hawks", "red")
    ali, veli = Player("Ali", "0"), Player("Veli", "00")

    team.add_player(ali)
    team.add_player(veli)

    assert team.players == (ali, veli)


def test_add_player_rejects_taken_number():
    team = Team("Hawks", "red")
    team.add_player(Player("Ali", "7"))

    with pytest.raises(ValueError):
        team.add_player(Player("Veli", "7"))


def test_add_player_allows_several_players_without_number():
    team = Team("Hawks", "red")

    team.add_player(Player("Ali"))
    team.add_player(Player("Ali"))

    assert len(team.players) == 2


def test_add_player_rejects_same_player_twice():
    team = Team("Hawks", "red")
    ali = Player("Ali")
    team.add_player(ali)

    with pytest.raises(ValueError):
        team.add_player(ali)


@pytest.mark.parametrize("player", ["Ali", None, 7])
def test_add_player_rejects_non_player(player):
    team = Team("Hawks", "red")

    with pytest.raises(ValueError):
        team.add_player(player)

    assert team.players == ()
