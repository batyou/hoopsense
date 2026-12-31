import pytest

from hoopsense.cli import keep_score, main, parse_basket
from hoopsense.domain import Match, Team


@pytest.fixture
def match():
    return Match(Team("Hawks", "red"), Team("Bulls", "white"))


@pytest.fixture
def type_lines(monkeypatch):
    """Answer each input() call with the next line, as if a user typed it."""

    def use(*lines):
        waiting = iter(lines)
        monkeypatch.setattr("builtins.input", lambda prompt: next(waiting))

    return use


def test_h_is_the_home_team_and_a_is_the_away_team(match):
    assert parse_basket("h 2", match) == (match.home, 2)
    assert parse_basket("a 1", match) == (match.away, 1)


@pytest.mark.parametrize("line", ["H 2", "  h   2  ", "h 2\n", "h2", "H2"])
def test_capital_letters_and_any_spacing_are_accepted(line, match):
    assert parse_basket(line, match) == (match.home, 2)


@pytest.mark.parametrize(
    "line", ["", "h", "2", "hh 2", "x 2", "2 h", "h two", "h -1", "h 1.5", "h 2 1", "h ٢"]
)
def test_line_that_is_not_a_side_and_a_number_is_rejected(line, match):
    with pytest.raises(ValueError, match="Type the side and the points"):
        parse_basket(line, match)


def test_points_the_rule_does_not_allow_are_left_to_the_match(match):
    assert parse_basket("h 3", match) == (match.home, 3)


def test_score_is_shown_at_the_start_after_each_basket_and_at_the_end(match, type_lines, capsys):
    type_lines("h 2", "a 1", "q")

    keep_score(match)

    assert capsys.readouterr().out.splitlines() == [
        "Hawks 0 - 0 Bulls",
        "Hawks 2 - 0 Bulls",
        "Hawks 2 - 1 Bulls",
        "Final score: Hawks 2 - 1 Bulls",
    ]


@pytest.mark.parametrize("bad_line", ["hello", "h 0", "h 3"])
def test_bad_line_is_explained_and_the_next_one_still_counts(bad_line, match, type_lines, capsys):
    type_lines(bad_line, "a 1", "q")

    keep_score(match)

    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 4  # start, explanation, score, final score
    assert lines[2] == "Hawks 0 - 1 Bulls"


def test_baskets_are_timed_from_the_start(match, type_lines):
    type_lines("h 2", "a 1", "q")
    times = iter([100.0, 112.5, 131.0])

    keep_score(match, clock=lambda: next(times))

    assert [event.time_s for event in match.events] == [12.5, 31.0]


def test_match_stops_and_shows_the_winner_when_a_team_wins(match, type_lines, capsys):
    type_lines("h 1", *["a 2"] * 11)  # no "q": the match has to stop by itself

    keep_score(match)

    assert capsys.readouterr().out.splitlines()[-3:] == [
        "Hawks 1 - 22 Bulls",
        "Final score: Hawks 1 - 22 Bulls",
        "Winner: Bulls",
    ]


def test_no_winner_is_shown_when_the_user_quits_early(match, type_lines, capsys):
    type_lines("h 2", "Q")

    keep_score(match)

    assert "Winner" not in capsys.readouterr().out


def test_main_uses_the_team_names_from_the_command_line(type_lines, capsys):
    type_lines("a 2", "q")

    main(["Lions", "Red Foxes"])

    assert "Final score: Lions 0 - 2 Red Foxes" in capsys.readouterr().out


@pytest.mark.parametrize("arguments", [[], ["Hawks"], ["Hawks", " "]])
def test_main_stops_with_an_error_when_a_team_name_is_missing(arguments):
    with pytest.raises(SystemExit) as stopped:
        main(arguments)

    assert stopped.value.code == 2


@pytest.mark.parametrize("stop", [EOFError, KeyboardInterrupt])
def test_main_still_shows_the_score_when_it_is_interrupted(stop, monkeypatch, capsys):
    answers = iter(["h 2"])

    def answer(prompt):
        for line in answers:
            return line
        raise stop

    monkeypatch.setattr("builtins.input", answer)

    main(["Hawks", "Bulls"])

    assert capsys.readouterr().out.endswith("Final score: Hawks 2 - 0 Bulls\n")


@pytest.mark.parametrize("away", ["Hawks", "hawks", " Hawks "])
def test_main_rejects_two_teams_with_the_same_name(away, capsys):
    with pytest.raises(SystemExit) as stopped:
        main(["Hawks", away])

    assert stopped.value.code == 2
    assert "different names" in capsys.readouterr().err
