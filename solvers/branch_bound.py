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
    """Calculate the Manhattan-based lower bound."""

    h = manhattan_distance(state)
    return g + h


def get_ordered_neighbors(state, g):
    """Return neighbours ordered by increasing lower bound."""

    neighbors = get_neighbors(state)

    return sorted(
        neighbors,
        key=lambda item: calculate_lower_bound(item[0], g + 1)
    )


def solve_branch_and_bound(
    start_state,
    max_nodes=500000,
    on_event=None
):
    """
    Solve the Fifteen Puzzle using Depth-First Branch and Bound.

    on_event is an optional callback that receives
    search events using the common team event structure.
    """

    if on_event is not None and not callable(on_event):
        raise TypeError("on_event must be callable")

    return _solve(start_state, max_nodes, on_event, False)


def solve_with_trace(start_state, on_event, max_nodes=500000):
    """Preserve the previous visualisation interface."""

    if not callable(on_event):
        raise TypeError("on_event must be callable")

    return _solve(start_state, max_nodes, on_event, True)


def _solve(start_state, max_nodes, on_event, legacy_trace):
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

    # Common visualisation event handler
    def emit_event(
        event_type,
        state,
        depth,
        bound,
        reason=None,
        solution_cost=None,
        **details
    ):

        if on_event is None:
            return

        # Preserve the previous trace format
        if legacy_trace:

            if event_type == "explore":
                return

            event = {
                "event": event_type,
                "state": state,
                "g": depth,
                "h": bound - depth,
                "f": bound,
                "best_cost": (
                    None if best_cost == float("inf")
                    else best_cost
                )
            }

            if reason is not None:
                event["reason"] = reason

            event.update(details)
            on_event(event)
            return

        # The common interface uses explore events
        # instead of separate move and expand events.
        if event_type in ("move", "expand"):
            return

        event = {
            "type": event_type,
            "state": state,
            "depth": depth,
            "g": depth,
            "h": bound - depth,
            "f": bound,
            "reason": reason,
            "solution_cost": solution_cost,
            "stats": {
                "nodes_generated": result["nodes_generated"],
                "nodes_expanded": result["nodes_expanded"],
                "nodes_pruned": result["nodes_pruned"],
                "backtracks": result["backtracks"]
            }
        }

        on_event(event)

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

    # Maintain the current search path
    current_path = [start_state]
    current_moves = []

    # Prevent cycles
    visited = {start_state}

    # Store the cheapest known arrival cost
    best_known_cost = {start_state: 0}

    # Count the initial state
    result["nodes_generated"] = 1

    # Calculate the initial lower bound
    initial_bound = calculate_lower_bound(start_state, 0)

    emit_event(
        "bound",
        start_state,
        0,
        initial_bound
    )

    limit_reached = False
    recursion_limit_reached = False

    # Recursive Depth-First Branch and Bound
    def dfs(state, g, bound):

        nonlocal best_cost, best_path, best_moves
        nonlocal limit_reached

        if limit_reached:
            return

        # Notify the visualisation module
        emit_event("explore", state, g, bound)

        # Prune non-improving branches
        if bound >= best_cost:

            result["nodes_pruned"] += 1

            emit_event(
                "prune",
                state,
                g,
                bound,
                reason="Lower bound cannot improve best cost",
                solution_cost=best_cost
            )

            return

        # Check whether the goal is reached
        if state == goal:

            emit_event(
                "goal",
                state,
                g,
                bound,
                reason="goal_reached",
                solution_cost=g
            )

            previous_best = best_cost

            # Update the best solution
            best_cost = g
            best_path = current_path.copy()
            best_moves = current_moves.copy()

            emit_event(
                "best_update",
                state,
                g,
                bound,
                reason="better_solution_found",
                solution_cost=best_cost,
                previous_cost=(
                    None if previous_best == float("inf")
                    else previous_best
                )
            )

            return

        # Check the node limit before expansion
        if result["nodes_generated"] >= max_nodes:

            limit_reached = True

            emit_event(
                "limit",
                state,
                g,
                bound,
                reason="Node limit reached"
            )

            return

        # Expand the current state
        result["nodes_expanded"] += 1

        emit_event("expand", state, g, bound)

        neighbors = []

        # Generate neighbours and calculate lower bounds
        for next_state, moved_tile in get_neighbors(state):

            new_g = g + 1

            new_bound = calculate_lower_bound(
                next_state,
                new_g
            )

            neighbors.append(
                (next_state, moved_tile, new_bound)
            )

            emit_event(
                "bound",
                next_state,
                new_g,
                new_bound,
                moved_tile=moved_tile
            )

        # Explore promising branches first
        neighbors.sort(key=lambda item: item[2])

        for next_state, moved_tile, new_bound in neighbors:

            if limit_reached:
                return

            # Stop when optimality is established
            if best_cost == initial_bound:
                return

            # Enforce the node limit
            if result["nodes_generated"] >= max_nodes:

                limit_reached = True

                emit_event(
                    "limit",
                    state,
                    g,
                    bound,
                    reason="Node limit reached"
                )

                return

            result["nodes_generated"] += 1

            new_g = g + 1

            # Cycle prevention
            if next_state in visited:

                result["nodes_pruned"] += 1

                emit_event(
                    "prune",
                    next_state,
                    new_g,
                    new_bound,
                    reason="Cycle detected",
                    moved_tile=moved_tile
                )

                continue

            # Avoid repeated expensive states
            if new_g >= best_known_cost.get(
                next_state, float("inf")
            ):

                result["nodes_pruned"] += 1

                emit_event(
                    "prune",
                    next_state,
                    new_g,
                    new_bound,
                    reason="Cheaper or equal path already exists",
                    moved_tile=moved_tile
                )

                continue

            # Update the best-known path cost
            best_known_cost[next_state] = new_g

            # Add the neighbouring state to the path
            visited.add(next_state)
            current_path.append(next_state)
            current_moves.append(moved_tile)

            emit_event(
                "move",
                next_state,
                new_g,
                new_bound,
                moved_tile=moved_tile
            )

            previous_cost = best_cost

            # Recursive DFS call
            dfs(next_state, new_g, new_bound)

            # Backtracking
            current_moves.pop()
            current_path.pop()
            visited.remove(next_state)

            result["backtracks"] += 1

            if legacy_trace:

                emit_event(
                    "backtrack",
                    state,
                    g,
                    bound,
                    moved_tile=moved_tile
                )

            else:

                if limit_reached:
                    reason = "search_interrupted"

                elif best_cost < previous_cost:
                    reason = "solution_found"

                else:
                    reason = "unsuccessful_branch"

                emit_event(
                    "backtrack",
                    next_state,
                    new_g,
                    new_bound,
                    reason=reason
                )

            if best_cost == initial_bound:
                return

    # Start recursive exploration
    try:
        dfs(start_state, 0, initial_bound)

    except RecursionError:
        recursion_limit_reached = True

    # Store the best available solution
    if best_path:

        result["solved"] = True
        result["path"] = best_path
        result["moves"] = best_moves
        result["solution_cost"] = best_cost

    # Determine the final search status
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
