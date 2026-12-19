import numpy as np

import markov_market as mm


def test_transition_rows_sum_to_one():
    assert np.allclose(mm.P.sum(axis=1), 1.0)


def test_cumulative_matrix_ends_at_one():
    cdf = mm.cumulative_matrix()
    assert np.allclose(cdf[:, -1], 1.0)
    assert np.all(np.diff(cdf, axis=1) >= 0)


def test_python_and_numba_give_identical_paths():
    rng = np.random.default_rng(1)
    draws = rng.random(10_000)
    cdf = mm.cumulative_matrix()
    py_path = mm.simulate_python(0, draws.tolist(), cdf.tolist())
    nb_path = mm.simulate_numba(0, draws, cdf)
    assert np.array_equal(py_path, nb_path)


def test_known_short_path():
    # Bull row of the cdf is [0.90, 0.975, 1]: u=0.95 -> Bear (1).
    # Bear row is [0.15, 0.95, 1]: u=0.10 -> Bull (0).
    # Bull again: u=0.99 -> Recession (2).
    cdf = mm.cumulative_matrix()
    path = mm.simulate_numba(0, np.array([0.95, 0.10, 0.99]), cdf)
    assert path.tolist() == [0, 1, 0, 2]


def test_fractions_sum_to_one():
    path = mm.simulate(n_days=1_000, seed=3)
    assert np.isclose(mm.calculate_fractions(path).sum(), 1.0)


def test_stationary_distribution_is_invariant():
    pi = mm.stationary_distribution()
    assert np.isclose(pi.sum(), 1.0)
    assert np.allclose(pi @ mm.P, pi)


def test_long_simulation_converges_to_theory():
    path = mm.simulate(n_days=1_000_000, seed=2026)
    assert np.allclose(mm.calculate_fractions(path), mm.stationary_distribution(), atol=0.01)
