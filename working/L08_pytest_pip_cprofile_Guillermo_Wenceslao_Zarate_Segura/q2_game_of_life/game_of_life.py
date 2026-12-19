"""Conway's Game of Life with NumPy.

The update rule is taken from my solution of L03 Q8 ("Game of Life
visualization"), moved into a function so that it can be unit tested.
Cells outside the board are treated as dead (zero padding).

Author: Guillermo Wenceslao Zarate Segura
"""

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view


def life_step(board):
    """Return the next generation of a 2D board of 0 (dead) and 1 (alive)."""

    windows = sliding_window_view(np.pad(board, 1), (3, 3))
    neighbors = windows.sum(axis=(-2, -1)) - board

    alive = (neighbors == 3) | ((neighbors == 2) & (board == 1))
    return alive.astype(int)


def run(board, steps):
    """Apply life_step `steps` times and return the final board."""

    for _ in range(steps):
        board = life_step(board)
    return board


def glider(size=30):
    """Board with a glider in the top-left corner (as in my L03 solution)."""

    board = np.zeros((size, size), dtype=int)
    board[1:4, 1:4] = [[0, 1, 0],
                       [0, 0, 1],
                       [1, 1, 1]]
    return board
