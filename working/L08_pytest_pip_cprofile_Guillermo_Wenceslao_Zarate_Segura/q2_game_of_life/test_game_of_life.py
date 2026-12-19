import numpy as np

from game_of_life import glider, life_step, run


def test_empty_board_stays_empty():
    board = np.zeros((5, 5), dtype=int)
    assert np.array_equal(life_step(board), board)


def test_single_cell_dies():
    board = np.zeros((5, 5), dtype=int)
    board[2, 2] = 1
    assert life_step(board).sum() == 0


def test_block_is_still_life():
    board = np.zeros((4, 4), dtype=int)
    board[1:3, 1:3] = 1
    assert np.array_equal(life_step(board), board)


def test_blinker_oscillates_with_period_two():
    board = np.zeros((5, 5), dtype=int)
    board[2, 1:4] = 1                     # horizontal line
    vertical = np.zeros((5, 5), dtype=int)
    vertical[1:4, 2] = 1                  # vertical line
    assert np.array_equal(life_step(board), vertical)
    assert np.array_equal(run(board, 2), board)


def test_glider_moves_one_cell_diagonally_every_four_steps():
    board = glider(10)
    after = run(board, 4)
    assert np.array_equal(after, np.roll(board, (1, 1), axis=(0, 1)))
    assert after.sum() == 5


def test_shape_and_input_are_preserved():
    board = glider(8)
    copy = board.copy()
    new = life_step(board)
    assert new.shape == board.shape
    assert np.array_equal(board, copy)    # the input board is not modified
