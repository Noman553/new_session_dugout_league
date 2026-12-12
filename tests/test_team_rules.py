import pytest

from dugout.errors import InvalidTeamError, PlayerNotFoundError
from dugout.models import find_player


def test_a_legal_team_passes(legal_team):
    assert legal_team.check_rules() == []


def test_legal_team_validates_without_raising(legal_team):
    legal_team.validate()


def test_eight_from_one_franchise_is_refused(franchise_heavy_team):
    with pytest.raises(InvalidTeamError):
        franchise_heavy_team.validate()


def test_the_franchise_team_breaks_that_rule_and_no_other(franchise_heavy_team):
    problems = franchise_heavy_team.check_rules()
    assert len(problems) == 1
    assert "7" in problems[0] or "franchise" in problems[0].lower()


def test_a_team_of_ten_is_refused(legal_team):
    legal_team.players.pop()
    with pytest.raises(InvalidTeamError):
        legal_team.validate()


def test_a_team_with_no_captain_is_refused(legal_team):
    legal_team.captain = None
    with pytest.raises(InvalidTeamError):
        legal_team.validate()


def test_unknown_player_id_raises(players):
    with pytest.raises(PlayerNotFoundError):
        find_player(players, "P999")
