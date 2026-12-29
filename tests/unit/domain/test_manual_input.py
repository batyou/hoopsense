import pytest

from hoopsense.domain.manual_input import ManualInput
from hoopsense.domain.match import Match
from hoopsense.domain.player import Player
from hoopsense.domain.team import Team


def test_new_input_has_no_event():
    assert ManualInput().next_event() is None


def test_basket_keeps_the_entered_values():
    hawks = Team("Hawks", "red")
    entry = ManualInput()

    entry.add_basket(hawks, time_s=12.5, points=2)
    basket = entry.next_event()

    assert basket.team is hawks
    assert basket.time_s == 12.5
    assert basket.points == 2
    assert basket.player is None


def test_baskets_come_out_in_the_order_they_were_entered():
    hawks = Team("Hawks", "red")
    entry = ManualInput()
    entry.add_basket(hawks, time_s=30.0, points=1)
    entry.add_basket(hawks, time_s=10.0, points=2)

    assert entry.next_event().time_s == 30.0
    assert entry.next_event().time_s == 10.0
    assert entry.next_event() is None


def test_invalid_basket_is_rejected_and_not_added():
    entry = ManualInput()

    with pytest.raises(ValueError):
        entry.add_basket(Team("Hawks", "red"), time_s=-1.0, points=2)

    assert entry.next_event() is None


def test_entered_baskets_change_the_score_only_after_they_are_sent():
    hawks, bulls = Team("Hawks", "red"), Team("Bulls", "white")
    match = Match(hawks, bulls)
    entry = ManualInput()
    entry.add_basket(hawks, time_s=12.5, points=2)
    entry.add_basket(bulls, time_s=31.0, points=1)
    assert match.score(hawks) == 0

    entry.send_to(match)

    assert match.score(hawks) == 2
    assert match.score(bulls) == 1
    assert entry.next_event() is None


def test_jersey_number_finds_the_scorer():
    hawks = Team("Hawks", "red")
    ali, can = Player("Ali", "0"), Player("Can", "00")
    hawks.add_player(ali)
    hawks.add_player(can)
    entry = ManualInput()

    entry.add_basket(hawks, time_s=12.5, points=2, number="00")

    basket = entry.next_event()
    assert basket.player is can
    assert (basket.team, basket.time_s, basket.points) == (hawks, 12.5, 2)


def test_number_is_looked_up_only_on_the_scoring_team():
    hawks, bulls = Team("Hawks", "red"), Team("Bulls", "white")
    bulls.add_player(Player("Ali", "23"))
    entry = ManualInput()

    with pytest.raises(ValueError, match="Hawks has no player with number 23"):
        entry.add_basket(hawks, time_s=12.5, points=2, number="23")

    assert entry.next_event() is None


def test_number_that_is_not_text_is_rejected():
    hawks = Team("Hawks", "red")
    hawks.add_player(Player("Ali", "23"))
    entry = ManualInput()

    with pytest.raises(ValueError):
        entry.add_basket(hawks, time_s=12.5, points=2, number=23)

    assert entry.next_event() is None


def test_team_that_is_not_a_team_is_rejected_even_with_a_number():
    with pytest.raises(ValueError):
        ManualInput().add_basket("Hawks", time_s=12.5, points=2, number="23")
