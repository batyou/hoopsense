from dataclasses import FrozenInstanceError

import pytest

from hoopsense.domain.player import Player


def test_player_keeps_name_and_number():
    player = Player("Ali", "7")

    assert player.name == "Ali"
    assert player.number == "7"


def test_player_number_is_optional():
    player = Player("Ali")

    assert player.number is None


@pytest.mark.parametrize(
    ("name", "stored"), [("  Ali  ", "Ali"), ("Ali\n", "Ali"), (" Ali Can ", "Ali Can")]
)
def test_player_name_is_stored_without_outer_spaces(name, stored):
    assert Player(name).name == stored


@pytest.mark.parametrize("name", ["", "   "])
def test_player_rejects_blank_name(name):
    with pytest.raises(ValueError):
        Player(name)


@pytest.mark.parametrize("name", [None, 7])
def test_player_rejects_non_text_name(name):
    with pytest.raises(ValueError):
        Player(name)


@pytest.mark.parametrize("number", ["-1", "100", "07", "000", "", "abc", 7, True, 7.5])
def test_player_rejects_invalid_number(number):
    with pytest.raises(ValueError):
        Player("Ali", number)


@pytest.mark.parametrize("number", [["7"], {"7": 1}])
def test_player_rejects_unhashable_number(number):
    with pytest.raises(ValueError):
        Player("Ali", number)


@pytest.mark.parametrize("number", ["0", "00", "1", "99"])
def test_player_accepts_valid_numbers(number):
    assert Player("Ali", number).number == number


@pytest.mark.parametrize(("field", "value"), [("name", "Veli"), ("number", "8")])
def test_player_cannot_be_changed(field, value):
    player = Player("Ali", "7")

    with pytest.raises(FrozenInstanceError):
        setattr(player, field, value)


def test_players_with_same_name_are_different_people():
    assert Player("Ali") != Player("Ali")


def test_player_is_exported_from_domain_package():
    from hoopsense.domain import Player as ExportedPlayer

    assert ExportedPlayer is Player
