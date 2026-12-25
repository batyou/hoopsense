import pytest

from hoopsense.domain.basket import Basket
from hoopsense.domain.event_source import EventSource
from hoopsense.domain.game_event import GameEvent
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
