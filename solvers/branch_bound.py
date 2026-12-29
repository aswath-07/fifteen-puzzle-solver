"""Depth-First Branch and Bound solver for the Fifteen Puzzle."""

from time import perf_counter

from puzzle import (
    goal_state,
    validate_board,
    is_solvable,
    get_neighbors,
    manhattan_distance
)

def calculate_lower_bound(state, g):
    """Calculate the lower bound using Manhattan distance."""
    h = manhattan_distance(state)
    return g + h


def get_ordered_neighbors(state, g):
    """Return neighbours ordered by increasing lower bound."""
    neighbors = get_neighbors(state)

    ordered_neighbors = sorted(
        neighbors,
        key=lambda item: calculate_lower_bound(item[0], g + 1)
    )

    return ordered_neighbors







def solve_branch_and_bound(start_state, max_nodes=500000):
    """Solve the Fifteen Puzzle using Depth-First Branch and Bound."""

    start_time = perf_counter()

    result = {
        "solved": False,
        "path": [],
        "moves": [],
        "solution_cost": None,
        "nodes_generated": 0,
        "nodes_expanded": 0,
        "nodes_pruned": 0,
        "backtracks": 0,
        "execution_time": 0.0,
        "optimal": False,
        "message": ""
    }

    if not validate_board(start_state):
        result["message"] = "Invalid puzzle board."
        result["execution_time"] = perf_counter() - start_time
        return result

    if not is_solvable(start_state):
        result["message"] = "Puzzle is unsolvable."
        result["execution_time"] = perf_counter() - start_time
        return result

    if start_state == goal_state():
        result["solved"] = True
        result["path"] = [start_state]
        result["solution_cost"] = 0
        result["nodes_generated"] = 1
        result["optimal"] = True
        result["message"] = "Puzzle is already solved."
        result["execution_time"] = perf_counter() - start_time
        return result









    best_cost = float("inf")
    best_path = []
    best_moves = []

    current_path = [start_state]
    current_moves = []

    visited = {start_state}
    best_known_cost = {start_state: 0}

    result["nodes_generated"] = 1

    initial_bound = calculate_lower_bound(start_state, 0)

    # Recursive Branch and Bound search will be added next.
    result["message"] = "Search initialised. Recursive search pending."
    result["execution_time"] = perf_counter() - start_time
    return result







