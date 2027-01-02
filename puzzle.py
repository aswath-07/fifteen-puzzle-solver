
def goal_state(size=4):
    """Return the solved puzzle board as a tuple."""
    return tuple(range(1, size * size)) + (0,)


def validate_board(board, size=4):
    """Return True if the board contains every required tile exactly once."""

    if not isinstance(size, int) or isinstance(size, bool) or size <= 0:
        return False

    if not isinstance(board, tuple):
        return False

    if len(board) != size * size:
        return False

    if any(not isinstance(tile, int) or isinstance(tile, bool) for tile in board):
        return False

    return set(board) == set(range(size * size))


def is_solvable(board, size=4):
    """Check whether a valid board can reach the goal configuration."""

    if not validate_board(board, size):
        raise ValueError("Invalid puzzle board")

    tiles = [tile for tile in board if tile != 0]

    inversions = 0

    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inversions += 1

    if size % 2 == 1:
        return inversions % 2 == 0

    blank_index = board.index(0)
    blank_row_from_bottom = size - (blank_index // size)

    return (inversions + blank_row_from_bottom) % 2 == 1


def get_neighbors(board, size=4):
    """Return valid neighbours as (neighbor_state, moved_tile) pairs."""

    if not validate_board(board, size):
        raise ValueError("Invalid puzzle board")

    blank_index = board.index(0)
    row = blank_index // size
    column = blank_index % size

    neighbors = []

    # Movement order: Up, Down, Left, Right
    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for row_change, column_change in directions:
        new_row = row + row_change
        new_column = column + column_change

        if 0 <= new_row < size and 0 <= new_column < size:
            new_index = new_row * size + new_column

            new_board = list(board)

            moved_tile = new_board[new_index]

            new_board[blank_index], new_board[new_index] = (
                new_board[new_index],
                new_board[blank_index]
            )

            neighbors.append((tuple(new_board), moved_tile))

    return neighbors


def manhattan_distance(board, size=4):
    """Calculate the total Manhattan distance, excluding the blank tile."""

    if not validate_board(board, size):
        raise ValueError("Invalid puzzle board")

    distance = 0

    for current_index, tile in enumerate(board):
        if tile == 0:
            continue

        goal_index = tile - 1

        current_row = current_index // size
        current_column = current_index % size

        goal_row = goal_index // size
        goal_column = goal_index % size

        distance += abs(current_row - goal_row) + abs(
            current_column - goal_column
        )

    return distance
