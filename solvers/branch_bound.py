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

    # Validate the input board
    if not validate_board(start_state):
        result["message"] = "Invalid puzzle board."
        result["execution_time"] = perf_counter() - start_time
        return result

    # Validate the node limit
    if (
        not isinstance(max_nodes, int)
        or isinstance(max_nodes, bool)
        or max_nodes <= 0
    ):
        result["message"] = "Node limit must be a positive integer."
        result["execution_time"] = perf_counter() - start_time
        return result

    # Check whether the puzzle is solvable
    if not is_solvable(start_state):
        result["message"] = "Puzzle is unsolvable."
        result["execution_time"] = perf_counter() - start_time
        return result

    goal = goal_state()

    # Check whether the puzzle is already solved
    if start_state == goal:
        result["solved"] = True
        result["path"] = [start_state]
        result["solution_cost"] = 0
        result["nodes_generated"] = 1
        result["optimal"] = True
        result["message"] = "Puzzle is already solved."
        result["execution_time"] = perf_counter() - start_time
        return result

    # Initialise the best solution
    best_cost = float("inf")
    best_path = []
    best_moves = []

    # Maintain the current search path
    current_path = [start_state]
    current_moves = []

    # Prevent cycles and repeated expensive paths
    visited = {start_state}
    best_known_cost = {start_state: 0}

    # Count the initial state
    result["nodes_generated"] = 1

    # Calculate the initial lower bound
    initial_bound = calculate_lower_bound(start_state, 0)

    limit_reached = False
    recursion_limit_reached = False

    # Recursive Depth-First Branch and Bound
    def dfs(state, g, bound):

        nonlocal best_cost, best_path, best_moves
        nonlocal limit_reached

        # Stop if the node limit has been reached
        if limit_reached:
            return

        # Prune non-improving branches
        if bound >= best_cost:
            result["nodes_pruned"] += 1
            return

        # Check whether the goal has been reached
        if state == goal:
            best_cost = g
            best_path = current_path.copy()
            best_moves = current_moves.copy()
            return

        # Check the node limit before expansion
        if result["nodes_generated"] >= max_nodes:
            limit_reached = True
            return

        # Expand the current state
        result["nodes_expanded"] += 1

        # Explore promising neighbours first
        neighbors = get_ordered_neighbors(state, g)

        for next_state, moved_tile in neighbors:

            if limit_reached:
                return

            # Stop if optimality is already established
            if best_cost == initial_bound:
                return

            # Enforce the node limit
            if result["nodes_generated"] >= max_nodes:
                limit_reached = True
                return

            result["nodes_generated"] += 1

            # Prevent cycles
            if next_state in visited:
                result["nodes_pruned"] += 1
                continue

            # Calculate the cost of the next state
            new_g = g + 1

            # Avoid repeated states with higher or equal cost
            if new_g >= best_known_cost.get(
                next_state, float("inf")
            ):
                result["nodes_pruned"] += 1
                continue

            # Calculate the lower bound
            new_bound = calculate_lower_bound(next_state, new_g)

            # Store the cheapest known arrival cost
            best_known_cost[next_state] = new_g

            # Add the next state to the current path
            visited.add(next_state)
            current_path.append(next_state)
            current_moves.append(moved_tile)

            # Recursive DFS call
            dfs(next_state, new_g, new_bound)

            # Backtrack
            current_moves.pop()
            current_path.pop()
            visited.remove(next_state)

            result["backtracks"] += 1

            # Stop if the solution matches the initial lower bound
            if best_cost == initial_bound:
                return

    # Start the recursive search
    try:
        dfs(start_state, 0, initial_bound)

    except RecursionError:
        recursion_limit_reached = True

    # Store the best solution found
    if best_path:
        result["solved"] = True
        result["path"] = best_path
        result["moves"] = best_moves
        result["solution_cost"] = best_cost

    # Handle interrupted searches
    if recursion_limit_reached:
        result["optimal"] = False
        result["message"] = (
            "Recursion limit reached. Optimality not proven."
        )

    elif limit_reached:
        result["optimal"] = False
        result["message"] = (
            "Node limit reached. Optimality not proven."
        )

    elif best_path:
        result["optimal"] = True
        result["message"] = "Optimal solution found."

    else:
        result["message"] = "No solution found."

    # Calculate execution time
    result["execution_time"] = perf_counter() - start_time

    return result
