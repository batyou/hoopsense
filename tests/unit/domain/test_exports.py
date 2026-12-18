from hoopsense import domain
from hoopsense.domain.team import Team


def test_team_is_exported_from_domain_package():
    assert domain.Team is Team
