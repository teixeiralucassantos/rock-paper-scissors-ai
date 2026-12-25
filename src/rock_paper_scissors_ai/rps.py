"""A rock-paper-scissors AI - built from scratch - exploits
whatever pattern the opponent falls into by learning, for each
move the opponent just made, which move they tended to make *next*
after making it before, then playing the counter to its best guess.

## Why a transition table, not just overall move frequency

Tracking only "the opponent plays rock 40% of the time" throws away
the single richest signal real players (and simple bots) tend to
leak: a dependency on their *own previous move*, not just an
overall preference - someone who often follows rock with scissors,
say, is giving away specific, exploitable information that a flat
frequency count can't capture. `_transitions` is keyed by the
opponent's previous move and maps to a counter of what they played
next each time that previous move occurred, so the prediction asks
"given they just played X, what did they tend to play after X
before", not "what do they play in general".

## Why there's nothing to predict from before the second round

A transition needs two consecutive moves to record - there's no
"previous move" before the opponent's first move, so prediction
only becomes possible starting from their second move onward.
Before that, and whenever the opponent's previous move has never
been followed by anything yet, the AI has no learned signal to act
on and falls back to picking uniformly at random, which is the
correct zero-information choice in a three-way symmetric game.

## Why the move to play is always the counter to the *predicted*
move, not the predicted move itself

The AI isn't trying to play the same thing the opponent will play -
it's trying to beat it. So once it has a predicted opponent move,
it never plays that move; it plays whichever of the other two moves
beats it (`rock` loses to `paper`, `paper` loses to `scissors`,
`scissors` loses to `rock`).
"""

from __future__ import annotations

import random
from collections import Counter, defaultdict

__all__ = ["PatternPredictor", "counter_move"]

_BEATS = {"rock": "paper", "paper": "scissors", "scissors": "rock"}
_MOVES = ("rock", "paper", "scissors")


def counter_move(move):
    """Returns the move that beats `move`."""
    return _BEATS[move]


class PatternPredictor:
    """Learns the opponent's move-after-move transition pattern
    and picks moves to counter its best prediction of what they'll
    play next."""

    def __init__(self, rng=None):
        self._rng = rng or random.Random()
        self._history = []
        self._transitions = defaultdict(Counter)

    def record_opponent_move(self, move):
        """Records a move the opponent actually played, learning
        the transition from their previous move to this one."""
        if self._history:
            self._transitions[self._history[-1]][move] += 1
        self._history.append(move)

    def predict_opponent_next_move(self):
        """Returns the opponent's most likely next move based on
        what followed their last move historically, or `None` if
        there's no learned signal yet."""
        if not self._history:
            return None
        counts = self._transitions.get(self._history[-1])
        if not counts:
            return None
        return counts.most_common(1)[0][0]

    def choose_move(self):
        """Returns the move the AI should play this round."""
        predicted = self.predict_opponent_next_move()
        if predicted is None:
            return self._rng.choice(_MOVES)
        return counter_move(predicted)
