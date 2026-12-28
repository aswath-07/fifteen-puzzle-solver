# Fifteen Puzzle - Shared Interfaces

## Board representation

- Board size: 4 x 4.
- Board data type: immutable Python tuple.
- Empty cell: 0.
- Goal state: (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 0).
- Each tile must appear exactly once.

## Puzzle Engine - puzzle.py

Member 1 owns this module.

### goal_state(size=4)

Returns the goal board as a tuple.

### validate_board(board, size=4)

Returns True for a valid board and False for an invalid board.

### is_solvable(board, size=4)

Checks whether a valid board is solvable.
Raises ValueError if the input board is invalid.

### get_neighbors(board, size=4)

Returns a list of pairs:

(neighbor_state, moved_tile)

- neighbor_state is a tuple.
- moved_tile is the number of the tile moved into the blank.
- Neighbour generation order must be deterministic.

### manhattan_distance(board, size=4)

Returns the total Manhattan distance of all numbered tiles.
The blank tile (0) is excluded.

## Solver interfaces

Member 2 owns solvers/backtracking.py.

solve_backtracking(start_state, max_depth=20, max_nodes=100000)

Member 3 owns solvers/branch_bound.py.

solve_branch_and_bound(start_state, max_nodes=500000)

Both functions must return a dictionary with these keys:

- solved: bool
- path: list of board states
- moves: list of moved tile numbers
- solution_cost: number of moves, or None
- nodes_generated: integer
- nodes_expanded: integer
- nodes_pruned: integer
- backtracks: integer
- execution_time: float, in seconds
- optimal: bool
- message: string

## Result conventions

- path must include the initial state and final state.
- moves[i] must describe the tile moved between path[i] and path[i+1].
- solution_cost must equal len(moves) when solved.
- An unsuccessful or interrupted search must not claim optimality.
- Backtracking may return its first solution and does not guarantee
  the shortest solution.
- Branch and Bound may claim optimality only after completing
  the required search and proving no better solution exists.
- Use None for solution_cost when no solution has been found.

## File ownership

- Member 1: puzzle.py
- Member 2: solvers/backtracking.py
- Member 3: solvers/branch_bound.py
- Member 4: main.py and benchmark.py
- Each member owns their individual test files.
- Do not modify another member's implementation files without agreement.
