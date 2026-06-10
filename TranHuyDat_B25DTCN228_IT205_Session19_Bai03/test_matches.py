from main import determine_winner


def test_team_a_wins():
    match = {
        "team_a": "T1",
        "team_b": "GENG",
        "score_a": 2,
        "score_b": 0,
        "status": "Completed",
    }
    assert determine_winner(match) == "T1"


def test_match_draw():
    match = {
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 1,
        "score_b": 1,
        "status": "Completed",
    }
    assert determine_winner(match) == "Draw"


def test_match_pending():
    match = {
        "team_a": "G2",
        "team_b": "FNC",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    }
    assert determine_winner(match) == "Not Started"
