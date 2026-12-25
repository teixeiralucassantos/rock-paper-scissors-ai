"""Rock-paper-scissors AI via opponent transition-pattern prediction, built from scratch."""

from .rps import PatternPredictor, counter_move

__version__ = "0.1.0"

__all__ = ["PatternPredictor", "counter_move"]
