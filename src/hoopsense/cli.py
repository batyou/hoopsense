"""Command line tool to keep the score of a match by hand."""

import argparse
import re
import time
from collections.abc import Callable, Sequence

from hoopsense.domain import ManualInput, Match, Team


def parse_basket(line: str, match: Match) -> tuple[Team, int]:
    """Read a typed line such as "h 2" as the scoring team and the points.

    "h" is the home team and "a" is the away team. The space is optional.
    Whether the points are allowed is not checked here, because the match knows its rule.

    Raises:
        ValueError: If the line is not a side and a whole number.
    """
    typed = re.fullmatch(r"([ha])\s*([0-9]+)", line.strip().lower())
    if typed is None:
        raise ValueError('Type the side and the points, for example "h 2" or "a 1".')
    side, points = typed.groups()
    return match.home if side == "h" else match.away, int(points)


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


def main(arguments: Sequence[str] | None = None) -> None:
    """Start the tool. The arguments are the two team names, taken from the command line."""
    parser = argparse.ArgumentParser(
        prog="python -m hoopsense", description="Keep the score of a 3x3 match by hand."
    )
    parser.add_argument("home", help="name of the first team")
    parser.add_argument("away", help="name of the second team")
    names = parser.parse_args(arguments)
    if names.home.strip().casefold() == names.away.strip().casefold():
        parser.error("The two teams need different names.")

    try:
        # A Team needs a jersey color, but only the video part will use it.
        match = Match(Team(names.home, "unknown"), Team(names.away, "unknown"))
    except ValueError as error:
        parser.error(str(error))

    print(f'Type "h 2" when {match.home.name} score 2, "a 1" when {match.away.name} score 1.')
    print('Type "q" to quit.')
    try:
        keep_score(match)
    except (EOFError, KeyboardInterrupt):  # Ctrl+Z or Ctrl+C: do not lose the score
        print("\nFinal score:", score_line(match))
