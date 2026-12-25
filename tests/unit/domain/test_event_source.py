import pytest

from hoopsense.domain.basket import Basket
from hoopsense.domain.event_source import EventSource
from hoopsense.domain.game_event import GameEvent
from hoopsense.domain.match import Match
from hoopsense.domain.team import Team


class FakeSource(EventSource):
    """A minimal concrete source, only used to test the base class."""

    def __init__(self, *events: GameEvent) -> None:
        self._waiting = list(events)

    def next_event(self) -> GameEvent | None:
        return self._waiting.pop(0) if self._waiting else None


def test_event_source_cannot_be_created_directly():
    with pytest.raises(TypeError):
        EventSource()


def test_source_gives_events_in_order_then_none():
    hawks = Team("Hawks", "red")
    first, second = Basket(hawks, 10.0, 1), Basket(hawks, 20.0, 2)
    source = FakeSource(first, second)

    assert source.next_event() is first
    assert source.next_event() is second
    assert source.next_event() is None


def test_send_to_adds_all_events_to_the_match():
    hawks, bulls = Team("Hawks", "red"), Team("Bulls", "white")
    match = Match(hawks, bulls)
    first, second = Basket(hawks, 10.0, 1), Basket(bulls, 20.0, 2)

    FakeSource(first, second).send_to(match)

    assert match.events == (first, second)
    assert match.score(hawks) == 1
    assert match.score(bulls) == 2


def test_send_to_keeps_the_events_behind_a_rejected_one():
    hawks = Team("Hawks", "red")
    match = Match(hawks, Team("Bulls", "white"))
    three_pointer, good = Basket(hawks, 10.0, 3), Basket(hawks, 20.0, 2)
    source = FakeSource(three_pointer, good)

    with pytest.raises(ValueError):
        source.send_to(match)
    assert match.events == ()

    source.send_to(match)
    assert match.events == (good,)


def test_send_to_rejects_non_match_and_keeps_the_event():
    basket = Basket(Team("Hawks", "red"), 10.0, 1)
    source = FakeSource(basket)

    with pytest.raises(ValueError):
        source.send_to("match")

    assert source.next_event() is basket
