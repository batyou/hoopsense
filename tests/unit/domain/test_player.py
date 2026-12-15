import pytest

from hoopsense.domain.player import Player


def test_player_keeps_name_and_number():
    player = Player("Ali", 7)

    assert player.name == "Ali"
    assert player.number == 7


def test_player_number_is_optional():
    player = Player("Ali")

    assert player.number is None


@pytest.mark.parametrize("name", ["", "   "])
def test_player_rejects_blank_name(name):
    with pytest.raises(ValueError):
        Player(name)
