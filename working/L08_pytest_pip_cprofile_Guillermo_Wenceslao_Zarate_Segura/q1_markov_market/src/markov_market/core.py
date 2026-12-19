"""Three-state Markov chain model of the stock market (Bull, Bear, Recession).

Code taken from my solution of L07 Q1 ("The stock market") and reorganised
into importable functions.

Author: Guillermo Wenceslao Zarate Segura
"""

import numpy as np
from numba import njit

STATES = ["Bull", "Bear", "Recession"]

# Transition probability matrix: P[i, j] = probability of going from state i to state j.
P = np.array([
    [0.90, 0.075, 0.025],
    [0.15, 0.800, 0.050],
    [0.25, 0.250, 0.500]
])


def cumulative_matrix(P=P):
    """Cumulative probabilities of each row of the transition matrix."""
    return np.cumsum(P, axis=1)


def simulate_python(start, draws, cdf):
    """Pure-Python simulation of the market path."""

    state = start
    path = [state]

    for u in draws:

        row = cdf[state]

        if u < row[0]:
            state = 0
        elif u < row[1]:
            state = 1
        else:
            state = 2

        path.append(state)

    return path


@njit
def simulate_numba(start, draws, cdf):
    """Numba-compiled simulation of the market path."""

    state = start
    path = np.empty(len(draws) + 1, dtype=np.int8)
    path[0] = state

    for i in range(len(draws)):

        u = draws[i]

        if u < cdf[state, 0]:
            state = 0
        elif u < cdf[state, 1]:
            state = 1
        else:
            state = 2

        path[i + 1] = state

    return path


def calculate_fractions(path):
    """Fraction of days spent in each state."""

    counts = np.bincount(path, minlength=3)
    fractions = counts / len(path)

    return fractions


def stationary_distribution(P=P):
    """Theoretical stationary distribution: solve pi * P = pi with sum(pi) = 1."""

    A = P.T - np.eye(3)
    A[-1] = [1, 1, 1]
    b = np.array([0, 0, 1])

    return np.linalg.solve(A, b)


def simulate(n_days=1_000_000, seed=2026, P=P):
    """Generate a random initial state and simulate n_days with Numba."""

    rng = np.random.default_rng(seed)
    start = int(rng.integers(3))
    draws = rng.random(n_days - 1)

    return simulate_numba(start, draws, cumulative_matrix(P))


def main():
    """Command-line entry point: print simulated and theoretical fractions."""

    path = simulate()
    simulated = calculate_fractions(path)
    theoretical = stationary_distribution()

    print(f"{'State':<15}{'Simulated':>12}{'Theory':>12}")
    for i in range(3):
        print(f"{STATES[i]:<15}{simulated[i]:>12.3%}{theoretical[i]:>12.3%}")


if __name__ == "__main__":
    main()
