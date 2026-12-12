from dugout.models import FantasyTeam


def test_round_trip_keeps_the_players(legal_team, players):
    saved = legal_team.to_dict()
    loaded = FantasyTeam.from_dict(saved, players)
    assert len(loaded.players) == len(legal_team.players)


def test_round_trip_keeps_the_credits(legal_team, players):
    saved = legal_team.to_dict()
    loaded = FantasyTeam.from_dict(saved, players)
    assert loaded.total_credits() == legal_team.total_credits()


def test_round_trip_keeps_the_captain(legal_team, players):
    saved = legal_team.to_dict()
    loaded = FantasyTeam.from_dict(saved, players)
    assert loaded.captain.player_id == legal_team.captain.player_id
    assert loaded.vice_captain.player_id == legal_team.vice_captain.player_id


def test_to_dict_saves_ids_not_whole_players(legal_team):
    saved = legal_team.to_dict()
    assert all(isinstance(pid, str) for pid in saved["player_ids"])
