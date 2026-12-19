"""markov_market: a three-state Markov chain model of the stock market."""

from .core import (
    STATES,
    P,
    cumulative_matrix,
    simulate_python,
    simulate_numba,
    calculate_fractions,
    stationary_distribution,
    simulate,
)

__version__ = "0.1.0"
