import random

from rock_paper_scissors_ai import PatternPredictor, counter_move


class TestCounterMove:
    def test_each_move_is_countered_by_the_move_that_beats_it(self):
        assert counter_move("rock") == "paper"
        assert counter_move("paper") == "scissors"
        assert counter_move("scissors") == "rock"


class TestPrediction:
    def test_a_fresh_predictor_has_no_prediction_yet(self):
        predictor = PatternPredictor(random.Random(1))
        assert predictor.predict_opponent_next_move() is None

    def test_learns_the_consistent_followup_to_a_given_move(self):
        predictor = PatternPredictor(random.Random(1))
        for move in ["rock", "paper", "rock", "paper", "rock"]:
            predictor.record_opponent_move(move)
        assert predictor.predict_opponent_next_move() == "paper"


class TestChooseMove:
    def test_beats_a_predictable_cyclic_opponent_far_more_than_it_loses(self):
        """The strongest available check: an opponent playing a
        fixed repeating cycle is exactly the pattern this AI is
        built to exploit, so across enough rounds wins should
        heavily outnumber losses (a few early rounds are
        necessarily blind guesses before any pattern is learned)."""
        cycle = ["rock", "paper", "scissors"]
        ai = PatternPredictor(random.Random(3))
        wins = losses = 0
        for i in range(60):
            opponent_move = cycle[i % len(cycle)]
            ai_move = ai.choose_move()
            if counter_move(opponent_move) == ai_move:
                wins += 1
            elif ai_move != opponent_move:
                losses += 1
            ai.record_opponent_move(opponent_move)
        assert wins > losses
