import pytest

from hoopsense.cli import parse_basket
from hoopsense.domain import Match, Team


@pytest.fixture
def match():
    return Match(Team("Hawks", "red"), Team("Bulls", "white"))


def test_h_is_the_home_team_and_a_is_the_away_team(match):
    assert parse_basket("h 2", match) == (match.home, 2)
    assert parse_basket("a 1", match) == (match.away, 1)


@pytest.mark.parametrize("line", ["H 2", "  h   2  ", "h 2\n"])
def test_capital_letters_and_extra_spaces_are_accepted(line, match):
    assert parse_basket(line, match) == (match.home, 2)


@pytest.mark.parametrize(
    "line", ["", "h", "2", "h2", "x 2", "2 h", "h two", "h -1", "h 1.5", "h 2 1"]
)
def test_line_that_is_not_a_side_and_a_number_is_rejected(line, match):
    with pytest.raises(ValueError, match="Type the side and the points"):
        parse_basket(line, match)


def test_points_the_rule_does_not_allow_are_left_to_the_match(match):
    assert parse_basket("h 3", match) == (match.home, 3)
