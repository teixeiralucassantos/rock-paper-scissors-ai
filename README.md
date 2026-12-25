# rock-paper-scissors-ai

A rock-paper-scissors AI - built entirely from scratch - exploits
whatever pattern the opponent falls into by learning, for each move
the opponent just made, which move they tended to make *next* after
making it before, then playing the counter to its best guess.

## Decisions worth knowing

- **A transition table, not just overall move frequency**: tracking
  only an overall preference throws away the richer signal of a
  dependency on the opponent's *own previous move* - the predictor
  is keyed by the opponent's previous move and maps to what they
  played next each time that move occurred.
- **Nothing to predict from before the second round**: a transition
  needs two consecutive moves to record, so prediction only becomes
  possible from the opponent's second move onward; with no learned
  signal yet, the AI falls back to picking uniformly at random, the
  correct zero-information choice in a three-way symmetric game.
- **Always plays the counter to the predicted move, never the
  predicted move itself**: the AI is trying to beat the opponent's
  likely move, not match it.

## Usage

```python
from rock_paper_scissors_ai import PatternPredictor

ai = PatternPredictor()
move = ai.choose_move()
# ... observe what the opponent actually played ...
ai.record_opponent_move(opponent_move)
```

## Tests

`pytest` (4 tests, including a full simulated game against a
predictable cyclic opponent) plus an end-to-end demo: 200 rounds
against an opponent with a realistic habit (repeating rock after
winning with it), and 300 rounds against a fully random opponent to
confirm the AI doesn't do worse than chance when there's genuinely
nothing to learn.

- `test_beats_a_predictable_cyclic_opponent_far_more_than_it_loses`
  is the strongest available correctness check - it verifies the
  learned pattern actually translates into won rounds, not just a
  correct-looking prediction in isolation.

## Known limitations

- Only learns a first-order dependency (what follows the single
  most recent move) - an opponent whose pattern depends on their
  last two or three moves, rather than just their last one, won't
  be fully exploited.
- Against a fully random opponent there is nothing to learn, so
  performance settles at the game's inherent 1/3 win-rate baseline,
  not better.
