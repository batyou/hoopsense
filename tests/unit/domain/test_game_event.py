import pytest

from hoopsense.domain.game_event import GameEvent
from hoopsense.domain.team import Team


class FakeEvent(GameEvent):
    """A minimal concrete event, only used to test the base class."""

    @property
    def points_scored(self) -> int:
        return 0


def test_game_event_cannot_be_created_directly():
    with pytest.raises(TypeError):
        GameEvent(Team("Hawks", "red"), 12.5)


def test_event_keeps_team_and_time():
    team = Team("Hawks", "red")

    event = FakeEvent(team, 12.5)

    assert event.team is team
    assert event.time_s == 12.5


@pytest.mark.parametrize("time_s", [0, 0.0])
def test_event_accepts_zero_time(time_s):
    event = FakeEvent(Team("Hawks", "red"), time_s)

    assert event.time_s == 0


@pytest.mark.parametrize("time_s", [-0.1, "12", None, True, float("nan"), float("inf")])
def test_event_rejects_invalid_time(time_s):
    with pytest.raises(ValueError):
        FakeEvent(Team("Hawks", "red"), time_s)


def test_event_rejects_non_team():
    with pytest.raises(ValueError):
        FakeEvent("Hawks", 1.0)
