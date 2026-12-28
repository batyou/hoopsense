from dataclasses import FrozenInstanceError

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


def test_team_name_and_color_are_stored_without_outer_spaces():
    team = Team(" Red Hawks ", "  red\n")

    assert team.name == "Red Hawks"
    assert team.jersey_color == "red"


@pytest.mark.parametrize(("field", "value"), [("name", ""), ("jersey_color", "blue")])
def test_team_name_and_color_cannot_be_changed(field, value):
    team = Team("Hawks", "red")

    with pytest.raises(FrozenInstanceError):
        setattr(team, field, value)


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


def test_player_by_number_finds_the_player():
    team = Team("Hawks", "red")
    ali = Player("Ali", "7")
    team.add_player(ali)
    team.add_player(Player("Veli", "10"))

    assert team.player_by_number("7") is ali


def test_player_by_number_returns_none_when_missing():
    team = Team("Hawks", "red")
    team.add_player(Player("Ali", "7"))

    assert team.player_by_number("8") is None


def test_player_by_number_tells_zero_and_double_zero_apart():
    team = Team("Hawks", "red")
    zero, double_zero = Player("Ali", "0"), Player("Veli", "00")
    team.add_player(zero)
    team.add_player(double_zero)

    assert team.player_by_number("0") is zero
    assert team.player_by_number("00") is double_zero


@pytest.mark.parametrize("number", [None, 7])
def test_player_by_number_rejects_non_text(number):
    team = Team("Hawks", "red")
    team.add_player(Player("Ali"))

    with pytest.raises(ValueError):
        team.player_by_number(number)


def test_player_by_number_skips_players_without_a_number():
    team = Team("Hawks", "red")
    veli = Player("Veli", "7")
    team.add_player(Player("Ali"))
    team.add_player(veli)

    assert team.player_by_number("7") is veli


def test_player_by_number_returns_none_for_an_empty_team():
    assert Team("Hawks", "red").player_by_number("7") is None
