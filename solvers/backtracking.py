import time
from puzzle import validate_board, is_solvable, get_neighbors, goal_state

def solve_backtracking(start_state, max_depth=20, max_nodes=100000):
    """
    Solve the Fifteen Puzzle using recursive Backtracking.
    """
    start_time = time.perf_counter()

    if not isinstance(max_depth, int) or isinstance(max_depth, bool) or max_depth < 0:
        raise ValueError("max_depth must be a non-negative integer")

    if not isinstance(max_nodes, int) or isinstance(max_nodes, bool) or max_nodes < 0:
        raise ValueError("max_nodes must be a non-negative integer")
    
    if not validate_board(start_state):
        return {
            "solved": False,
            "path": [],
            "moves": [],
            "solution_cost": None,
            "nodes_generated": 0,
            "nodes_expanded": 0,
            "nodes_pruned": 0,
            "backtracks": 0,
            "execution_time": time.perf_counter() - start_time,
            "optimal": False,
            "message": "Invalid puzzle board"
        }

    if not is_solvable(start_state):
        return {
            "solved": False,
            "path": [],
            "moves": [],
            "solution_cost": None,
            "nodes_generated": 0,
            "nodes_expanded": 0,
            "nodes_pruned": 0,
            "backtracks": 0,
            "execution_time": time.perf_counter() - start_time,
            "optimal": False,
            "message": "Puzzle is not solvable"
        }
    
    path = [start_state]
    moves = []
    visited_on_path = {start_state}
    nodes_generated = 0
    nodes_expanded = 0
    nodes_pruned = 0
    backtracks = 0

    limit_reached = False

    goal = goal_state()
    
    
    def dfs(current_board, depth):
        nonlocal nodes_generated, nodes_expanded, nodes_pruned, backtracks, limit_reached

        if current_board == goal:
            return True
        
        if depth >= max_depth:
            nodes_pruned += 1
            return False
        
        if nodes_generated >= max_nodes:
            limit_reached = True
            return False
        neighbors = get_neighbors(current_board)
        nodes_expanded += 1

        for neighbor, moved_tile in neighbors:
            if limit_reached or nodes_generated >= max_nodes:
                limit_reached = True
                return False

            nodes_generated += 1

            if neighbor in visited_on_path:
                nodes_pruned += 1
                continue
            path.append(neighbor)
            visited_on_path.add(neighbor)
            moves.append(moved_tile)

            if dfs(neighbor, depth + 1):
                return True
            visited_on_path.remove(neighbor)
            path.pop()
            moves.pop()
            backtracks += 1
        return False

    solved = dfs(start_state, 0)
    execution_time = time.perf_counter() - start_time

    if solved:
        message = "Solution found"
        solution_cost = len(moves)
    elif limit_reached:
        message = "Node limit reached"
        solution_cost = None
    else:
        message = "No solution found within the given depth limit"
        solution_cost = None

    return {
        "solved": solved,
        "path": path if solved else [],
        "moves": moves if solved else [],
        "solution_cost": solution_cost,
        "nodes_generated": nodes_generated,
        "nodes_expanded": nodes_expanded,
        "nodes_pruned": nodes_pruned,
        "backtracks": backtracks,
        "execution_time": execution_time,
        "optimal": False,
        "message": message
    }