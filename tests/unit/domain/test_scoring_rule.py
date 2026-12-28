from dataclasses import FrozenInstanceError

import pytest

from hoopsense.domain.scoring_rule import THREE_ON_THREE, ScoringRule


def test_rule_keeps_target_score():
    assert ScoringRule(21, (1, 2)).target_score == 21


@pytest.mark.parametrize("target", [0, -1, True, 21.0, "21", None])
def test_rule_rejects_invalid_target_score(target):
    with pytest.raises(ValueError):
        ScoringRule(target, (1, 2))


@pytest.mark.parametrize(("score", "won"), [(0, False), (20, False), (21, True), (25, True)])
def test_has_won_when_score_reaches_target(score, won):
    assert ScoringRule(21, (1, 2)).has_won(score) is won


@pytest.mark.parametrize("score", [-1, True, 20.5, "20", None])
def test_has_won_rejects_invalid_score(score):
    with pytest.raises(ValueError):
        ScoringRule(21, (1, 2)).has_won(score)


def test_rule_keeps_allowed_points():
    assert ScoringRule(21, (1, 2)).allowed_points == (1, 2)


@pytest.mark.parametrize("allowed", [(), (0,), (1, True), (1, 2.0), [1, 2], None, 2])
def test_rule_rejects_invalid_allowed_points(allowed):
    with pytest.raises(ValueError):
        ScoringRule(21, allowed)


@pytest.mark.parametrize(
    ("points", "accepted"), [(1, True), (2, True), (0, False), (-1, False), (3, False)]
)
def test_accepts_points_only_when_allowed(points, accepted):
    assert ScoringRule(21, (1, 2)).accepts_points(points) is accepted


@pytest.mark.parametrize("points", [True, 1.0, "1", None])
def test_accepts_points_rejects_invalid_points(points):
    with pytest.raises(ValueError):
        ScoringRule(21, (1, 2)).accepts_points(points)


def test_three_on_three_rule_has_the_fiba_numbers():
    assert THREE_ON_THREE.target_score == 21
    assert THREE_ON_THREE.allowed_points == (1, 2)


def test_three_on_three_rule_rejects_three_pointer():
    assert THREE_ON_THREE.accepts_points(3) is False


def test_three_on_three_match_ends_at_21():
    assert THREE_ON_THREE.has_won(20) is False
    assert THREE_ON_THREE.has_won(21) is True


def test_rules_are_equal_whatever_the_order_or_repeats_of_points():
    assert ScoringRule(21, (2, 1)) == ScoringRule(21, (1, 2))
    assert ScoringRule(21, (1, 1, 2)) == ScoringRule(21, (1, 2))


@pytest.mark.parametrize(("field", "value"), [("target_score", 11), ("allowed_points", (3,))])
def test_rule_cannot_be_changed(field, value):
    rule = ScoringRule(21, (1, 2))

    with pytest.raises(FrozenInstanceError):
        setattr(rule, field, value)


def test_rule_rejects_negative_allowed_points():
    with pytest.raises(ValueError):
        ScoringRule(21, (-1,))
