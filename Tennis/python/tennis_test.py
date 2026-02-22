import pytest
from tennis import TennisGameDefactored1

@pytest.fixture
def game():
    return TennisGameDefactored1("Alice", "Bob")

def test_initial_score(game):
    assert game.score() == "Love-All"

def test_player1_scores_once(game):
    game.won_point("Alice")
    assert game.score() == "Fifteen-Love"

def test_player2_scores_once(game):
    game.won_point("Bob")
    assert game.score() == "Love-Fifteen"

def test_score_30_15(game):
    game.won_point("Alice")
    game.won_point("Alice")
    game.won_point("Bob")
    assert game.score() == "Thirty-Fifteen"

def test_deuce(game):
    for _ in range(3):
        game.won_point("Alice")
        game.won_point("Bob")
    assert game.score() == "Forty-All"

def test_advantage_player1(game):
    for _ in range(4):
        game.won_point("Alice")
    for _ in range(3):
        game.won_point("Bob")
    assert game.score() == "Advantage Alice"

def test_advantage_player2(game):
    for _ in range(3):
        game.won_point("Alice")
    for _ in range(4):
        game.won_point("Bob")
    assert game.score() == "Advantage Bob"

def test_win_player1(game):
    for _ in range(4):
        game.won_point("Alice")
    for _ in range(2):
        game.won_point("Bob")
    assert game.score() == "Win for Alice"

def test_win_player2(game):
    for _ in range(2):
        game.won_point("Alice")
    for _ in range(4):
        game.won_point("Bob")
    assert game.score() == "Win for Bob"

def test_score_intermediate(game):
    game.won_point("Alice")
    game.won_point("Bob")
    game.won_point("Bob")
    assert game.score() == "Fifteen-Thirty"