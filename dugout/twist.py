"""Your own twist. YOURS TO WRITE.

Pick one of the three. Whichever you pick, three things must be true by
Sunday evening, and Deliverable 4 checks all three:

    it lives here, in dugout/twist.py
    it is visible in a reply from your API, not only in a notebook
    two tests prove it does what you say it does

--------------------------------------------------------------------------
Auto-pick        Given what every player has actually scored this season and
                 what they cost, return the best legal XI under 100 credits.

                 A greedy method is fine and is easier to defend: rank
                 everyone by points per credit, then take the best player you
                 can still afford who does not break a role or franchise
                 limit, until you have eleven. It is not the optimal XI. It
                 is legal, explainable in fifteen seconds, and finished.

Price moves      Credits rise and fall with the last three matches' points,
                 so form costs money. Decide the step size and write it into
                 your README, because nobody can check a rule you kept in
                 your head.

Form predictor   Predict a player's next-match points from their last three,
                 then report how far off you were. The prediction can be as
                 simple as the mean of the last three. The honest part is
                 measuring the error and printing it, not hiding it.
--------------------------------------------------------------------------

Write the endpoint first, returning a hard-coded answer, and wire it into
api.py. Then make the answer real. That way you are never more than five
minutes away from something you can demo.
"""


def suggest(players, matches, roles):
    """Return your twist's answer as a dict of plain values, ready for JSON.

    Rename this to whatever your twist actually does. Keep the return value
    a plain dict: it has to survive being turned into JSON by FastAPI.
    """
    pass
