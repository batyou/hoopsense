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


@pytest.mark.parametrize("number", [-1, 100])
def test_player_rejects_number_out_of_range(number):
    with pytest.raises(ValueError):
        Player("Ali", number)


@pytest.mark.parametrize("number", [0, 99])
def test_player_accepts_edge_numbers(number):
    assert Player("Ali", number).number == number


def test_player_is_exported_from_domain_package():
    from hoopsense.domain import Player as ExportedPlayer

    assert ExportedPlayer is Player
