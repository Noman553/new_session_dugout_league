"""Two tests on your own twist. YOURS TO WRITE, and Deliverable 4 requires them.

Whichever twist you picked, the two tests have the same shape:

    one test that it obeys the league rules
    one test that the number it produces is better than doing nothing

    Auto-pick        the XI it suggests passes check_rules(), and it scores
                     more than the XI you picked by hand in week 1
    Price moves      the new credits are still positive and the squad still
                     fits the budget, and a player who scored heavily last
                     week got dearer
    Form predictor   it returns a number for a player who has played, and
                     its average error is smaller than always predicting zero

Avoid `assert result is not None`. That passes for any function that returns
anything, including a wrong answer, and check_tests.py will tell you so.

Session 14 and Session 15.
"""


def test_my_twist_obeys_the_rules(players):
    """The league's own checker is the judge, not your opinion of the answer."""
    pass


def test_my_twist_is_better_than_doing_nothing(players, legal_team):
    """Compare it with the obvious baseline. If it cannot win, it does nothing."""
    pass
