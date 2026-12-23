"""
Tic Tac Toe Player
"""

import copy
import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [
        [EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY]
    ]


def player(board):
    """
    Returns player who has the next turn on a board.
    """

    x = 0
    o = 0

    for row in board:
        for cell in row:
            if cell == X:
                x += 1
            elif cell == O:
                o += 1

    if x == o:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """

    available = set()

    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                available.add((i, j))

    return available


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """

    if action not in actions(board):
        raise Exception("Invalid action")

    new_board = copy.deepcopy(board)

    i, j = action

    new_board[i][j] = player(board)

    return new_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """

    # Check rows
    for i in range(3):
        if all(cell == X for cell in board[i]):
            return X

        if all(cell == O for cell in board[i]):
            return O

    # Check columns
    for j in range(3):
        if board[0][j] == X and board[1][j] == X and board[2][j] == X:
            return X

        if board[0][j] == O and board[1][j] == O and board[2][j] == O:
            return O

    # Check main diagonal
    if board[0][0] == X and board[1][1] == X and board[2][2] == X:
        return X

    if board[0][0] == O and board[1][1] == O and board[2][2] == O:
        return O

    # Check other diagonal
    if board[0][2] == X and board[1][1] == X and board[2][0] == X:
        return X

    if board[0][2] == O and board[1][1] == O and board[2][0] == O:
        return O

    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """

    act = actions(board)
    win = winner(board)

    if win is not None or not act:
        return True

    return False


def utility(board):
    """
    Returns 1 if X has won the game,
    -1 if O has won,
    0 otherwise.
    """

    winn = winner(board)

    if winn == X:
        return 1

    elif winn == O:
        return -1

    else:
        return 0


def max_value(board):

    if terminal(board):
        return utility(board)

    v = float("-inf")

    for action in actions(board):
        v = max(v, min_value(result(board, action)))

    return v


def min_value(board):

    if terminal(board):
        return utility(board)

    v = float("inf")

    for action in actions(board):
        v = min(v, max_value(result(board, action)))

    return v


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """

    if terminal(board):
        return None

    play = player(board)

    # X is the maximizing player
    if play == X:

        v = float("-inf")
        best_action = None

        for action in actions(board):

            value = min_value(result(board, action))

            if value > v:
                v = value
                best_action = action

        return best_action

    # O is the minimizing player
    elif play == O:

        v = float("inf")
        best_action = None

        for action in actions(board):

            value = max_value(result(board, action))

            if value < v:
                v = value
                best_action = action

        return best_action