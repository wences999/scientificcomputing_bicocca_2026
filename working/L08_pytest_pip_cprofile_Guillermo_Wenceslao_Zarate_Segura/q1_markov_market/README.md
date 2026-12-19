# markov-market-gwzs

A three-state Markov chain model of the stock market (Bull, Bear, Recession),
with a pure-Python and a Numba implementation. It comes from my solution of
exercise L07 Q1 of the Scientific Computing class (Milano-Bicocca).

Author: Guillermo Wenceslao Zarate Segura

## Install

From TestPyPI (numpy and numba come from the real PyPI):

```bash
pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ markov-market-gwzs
```

From a local copy:

```bash
pip install .
```

## Use

```python
import markov_market as mm

path = mm.simulate(n_days=1_000_000, seed=2026)
print(mm.calculate_fractions(path))     # simulated fractions
print(mm.stationary_distribution())     # theoretical fractions
```

or from the terminal:

```bash
markov-market
```

## Tests

```bash
pip install ".[test]"
pytest
```
