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

    return sorted(
        neighbors,
        key=lambda item: calculate_lower_bound(item[0], g + 1)
    )


def solve_branch_and_bound(start_state, max_nodes=500000):
    """Solve the puzzle using the standard team interface."""

    return _solve(start_state, max_nodes, None)


def solve_with_trace(start_state, on_event, max_nodes=500000):
    """Solve the puzzle while sending visualisation events."""

    if not callable(on_event):
        raise TypeError("on_event must be a callable function.")

    return _solve(start_state, max_nodes, on_event)


def _solve(start_state, max_nodes, on_event):
    """Internal Depth-First Branch and Bound implementation."""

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

    best_cost = float("inf")
    best_path = []
    best_moves = []

    # Send information to the visualisation module
    def emit(event, state, g, bound, **details):

        if on_event is not None:

            data = {
                "event": event,
                "state": state,
                "g": g,
                "h": bound - g,
                "f": bound,
                "best_cost": (
                    None if best_cost == float("inf")
                    else best_cost
                )
            }

            data.update(details)
            on_event(data)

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

    # Check puzzle solvability
    if not is_solvable(start_state):
        result["message"] = "Puzzle is unsolvable."
        result["execution_time"] = perf_counter() - start_time
        return result

    goal = goal_state()

    # Maintain the current search path
    current_path = [start_state]
    current_moves = []

    # Prevent cycles and repeated expensive paths
    visited = {start_state}
    best_known_cost = {start_state: 0}

    # Count the initial state
    result["nodes_generated"] = 1

    initial_bound = calculate_lower_bound(start_state, 0)

    emit("bound", start_state, 0, initial_bound)

    limit_reached = False
    recursion_limit_reached = False

    # Recursive Depth-First Branch and Bound
    def dfs(state, g, bound):

        nonlocal best_cost, best_path, best_moves
        nonlocal limit_reached

        if limit_reached:
            return

        # Prune non-improving branches
        if bound >= best_cost:

            result["nodes_pruned"] += 1

            emit(
                "prune",
                state,
                g,
                bound,
                reason="Lower bound cannot improve best cost"
            )

            return

        # Check whether the goal has been reached
        if state == goal:

            emit("goal", state, g, bound)

            previous_best = best_cost

            best_cost = g
            best_path = current_path.copy()
            best_moves = current_moves.copy()

            emit(
                "best_update",
                state,
                g,
                bound,
                previous_cost=(
                    None if previous_best == float("inf")
                    else previous_best
                )
            )

            return

        # Check the node limit
        if result["nodes_generated"] >= max_nodes:

            limit_reached = True

            emit(
                "limit",
                state,
                g,
                bound,
                reason="Node limit reached"
            )

            return

        # Expand the current state
        result["nodes_expanded"] += 1

        emit("expand", state, g, bound)

        # Calculate neighbour bounds once
        neighbors = []

        for next_state, moved_tile in get_neighbors(state):

            new_g = g + 1
            new_bound = calculate_lower_bound(next_state, new_g)

            neighbors.append(
                (next_state, moved_tile, new_bound)
            )

            emit(
                "bound",
                next_state,
                new_g,
                new_bound,
                moved_tile=moved_tile
            )

        # Explore promising neighbours first
        neighbors.sort(key=lambda item: item[2])

        for next_state, moved_tile, new_bound in neighbors:

            if limit_reached:
                return

            # The initial lower bound has been achieved
            if best_cost == initial_bound:
                return

            # Enforce the node limit
            if result["nodes_generated"] >= max_nodes:

                limit_reached = True

                emit(
                    "limit",
                    state,
                    g,
                    bound,
                    reason="Node limit reached"
                )

                return

            result["nodes_generated"] += 1

            new_g = g + 1

            # Prevent cycles
            if next_state in visited:

                result["nodes_pruned"] += 1

                emit(
                    "prune",
                    next_state,
                    new_g,
                    new_bound,
                    moved_tile=moved_tile,
                    reason="Cycle detected"
                )

                continue

            # Avoid repeated expensive states
            if new_g >= best_known_cost.get(
                next_state, float("inf")
            ):

                result["nodes_pruned"] += 1

                emit(
                    "prune",
                    next_state,
                    new_g,
                    new_bound,
                    moved_tile=moved_tile,
                    reason="Cheaper or equal path already exists"
                )

                continue

            # Store the cheapest known arrival cost
            best_known_cost[next_state] = new_g

            # Add state to the current path
            visited.add(next_state)
            current_path.append(next_state)
            current_moves.append(moved_tile)

            emit(
                "move",
                next_state,
                new_g,
                new_bound,
                moved_tile=moved_tile
            )

            # Recursive DFS call
            dfs(next_state, new_g, new_bound)

            # Backtrack
            current_moves.pop()
            current_path.pop()
            visited.remove(next_state)

            result["backtracks"] += 1

            emit(
                "backtrack",
                state,
                g,
                bound,
                moved_tile=moved_tile
            )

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

        if start_state == goal:
            result["message"] = "Puzzle is already solved."
        else:
            result["message"] = "Optimal solution found."

    else:

        result["message"] = "No solution found."

    # Calculate execution time
    result["execution_time"] = perf_counter() - start_time

    return result
