import pytest

from hoopsense.domain.scoring_rule import ScoringRule


def test_rule_keeps_target_score():
    assert ScoringRule(21).target_score == 21


@pytest.mark.parametrize("target", [0, -1, True, 21.0, "21", None])
def test_rule_rejects_invalid_target_score(target):
    with pytest.raises(ValueError):
        ScoringRule(target)


@pytest.mark.parametrize(("score", "won"), [(0, False), (20, False), (21, True), (25, True)])
def test_has_won_when_score_reaches_target(score, won):
    assert ScoringRule(21).has_won(score) is won


@pytest.mark.parametrize("score", [-1, True, 20.5, "20", None])
def test_has_won_rejects_invalid_score(score):
    with pytest.raises(ValueError):
        ScoringRule(21).has_won(score)
