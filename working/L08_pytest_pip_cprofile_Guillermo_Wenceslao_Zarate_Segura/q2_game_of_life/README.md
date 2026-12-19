# Game of Life: unit tests with GitHub Actions

Exercise L08 Q2 ("My own test") of the Scientific Computing class (Milano-Bicocca).

Author: Guillermo Wenceslao Zarate Segura

- `game_of_life.py`: the Game of Life update rule from my solution of L03 Q8.
- `test_game_of_life.py`: unit tests (empty board, single cell, block, blinker, glider, shape).
- `.github/workflows/tests.yml`: GitHub Action that runs `pytest` on every push and pull request.

The `main` branch is protected: changes go through a pull request and can be merged
only if the `tests` check passes.

Run the tests locally:

```bash
pip install -r requirements.txt
pytest -v
```
