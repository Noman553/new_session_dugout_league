from dugout.points import (
    RUNS_BONUS,
    batting_points,
    bowling_points,
    fielding_points,
    highest_bonus,
    multiplier_for,
)


def test_fifty_earns_sixteen_and_not_twenty_four():
    assert highest_bonus(50, RUNS_BONUS) == 16


def test_twenty_nine_earns_nothing():
    assert highest_bonus(29, RUNS_BONUS) == 0


def test_a_thirty_is_eight_and_a_hundred_is_thirty_two():
    assert highest_bonus(30, RUNS_BONUS) == 8
    assert highest_bonus(100, RUNS_BONUS) == 32


def test_duck_costs_a_batter_two(make_card):
    duck = make_card([0, 0, 0], dismissed=True)
    assert batting_points(duck, "BAT") == -2


def test_duck_is_free_for_a_bowler(make_card):
    duck = make_card([0, 0, 0], dismissed=True)
    assert batting_points(duck, "BOWL") == 0


def test_not_out_for_zero_is_not_a_duck(make_card):
    not_out = make_card([0, 0], dismissed=False)
    assert batting_points(not_out, "BAT") == 0


def test_boundaries_pay_on_top_of_the_runs(make_card):
    # 4 + 6 = 10 runs, +1 for four, +2 for six = 13
    innings = make_card([4, 6])
    assert batting_points(innings, "BAT") == 13


def test_run_out_is_not_the_bowlers_wicket(make_card):
    card = make_card([], run_outs=1, wickets_credited=0)
    assert bowling_points(card) == 0
    assert fielding_points(card) == 6


def test_captain_doubles_and_vice_captain_adds_half(legal_team):
    regular = [
        p for p in legal_team.players
        if p.player_id not in (legal_team.captain.player_id, legal_team.vice_captain.player_id)
    ][0]
    assert multiplier_for(legal_team.captain, legal_team) == 2.0
    assert multiplier_for(legal_team.vice_captain, legal_team) == 1.5
    assert multiplier_for(regular, legal_team) == 1.0
