"""Command line tool to keep the score of a match by hand."""

from hoopsense.domain import Match, Team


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
