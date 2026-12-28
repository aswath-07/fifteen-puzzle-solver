def goal_state(size=4):
    """Return the solved puzzle board as a tuple."""
    raise NotImplementedError


def validate_board(board, size=4):
    """Return True if the board contains every required tile exactly once."""
    raise NotImplementedError


def is_solvable(board, size=4):
    """Check whether a valid board can reach the goal configuration."""
    raise NotImplementedError


def get_neighbors(board, size=4):
    """Return valid neighbours as (neighbor_state, moved_tile) pairs."""
    raise NotImplementedError


def manhattan_distance(board, size=4):
    """Calculate the total Manhattan distance, excluding the blank tile."""
    raise NotImplementedError
