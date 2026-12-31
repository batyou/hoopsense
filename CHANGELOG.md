# Changelog

Changes that matter to someone using HoopSense are listed here, newest first. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and version numbers follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Command line tool to keep the score by hand: `python -m hoopsense Hawks Bulls`.
- `EventSource`, the base class for everything that gives events to a match.
- `ManualInput`, which keeps baskets entered by hand and sends them to a match in the order they were entered. A jersey number finds the scorer.

## [0.1.0] - 2026-12-30

The 3x3 scoring layer. It is used from Python code and needs no video.

### Added

- `Player` with an optional jersey number. "0" and "00" are different numbers.
- `Team` with a jersey color and a roster. A jersey number can be used once per team.
- `Team.player_by_number` to find a player by jersey number.
- `GameEvent`, the base class of everything recorded during a match, and `Basket`.
- `ScoringRule` for the target score and the allowed basket points, and the ready `THREE_ON_THREE` rule.
- `Match`, which keeps the score of two teams, rejects baskets the rule does not allow and ends when a team reaches the target score.

[Unreleased]: https://github.com/batyou/hoopsense/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/batyou/hoopsense/releases/tag/v0.1.0
