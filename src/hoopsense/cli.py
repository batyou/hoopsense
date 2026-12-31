"""Command line tool to keep the score of a match by hand."""

import time
from collections.abc import Callable

from hoopsense.domain import ManualInput, Match, Team


def parse_basket(line: str, match: Match) -> tuple[Team, int]:
    """Read a typed line such as "h 2" as the scoring team and the points.

    "h" is the home team and "a" is the away team. Whether the points are allowed is not
    checked here, because the match knows its rule.

    Raises:
        ValueError: If the line is not a side and a whole number.
    """
    sides = {"h": match.home, "a": match.away}
    parts = line.lower().split()
    if len(parts) != 2 or parts[0] not in sides or not parts[1].isdecimal():
        raise ValueError('Type the side and the points, for example "h 2" or "a 1".')
    side, points = parts
    return sides[side], int(points)


def score_line(match: Match) -> str:
    """Write the score on one line, for example "Hawks 2 - 1 Bulls"."""
    home, away = match.teams
    return f"{home.name} {match.score(home)} - {match.score(away)} {away.name}"


def keep_score(match: Match, clock: Callable[[], float] = time.monotonic) -> None:
    """Ask for baskets and show the score after each one.

    It stops when a team wins or the user types "q".

    A line that cannot be read or a basket the match rejects is explained and asked again.

    Args:
        match: The match the baskets are added to.
        clock: Gives the current time in seconds. Baskets are timed from the start of
            this function.
    """
    entry = ManualInput()
    start = clock()
    print(score_line(match))
    while not match.is_over and (line := input("> ")).strip().lower() != "q":
        try:
            team, points = parse_basket(line, match)
            entry.add_basket(team, clock() - start, points)
            entry.send_to(match)
        except ValueError as error:
            print(error)
        else:
            print(score_line(match))
    print("Final score:", score_line(match))
    if match.winner is not None:
        print("Winner:", match.winner.name)
