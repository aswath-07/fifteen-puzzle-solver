# Depth-First Branch and Bound Algorithm

## 1. Introduction

Branch and Bound is an algorithmic technique used to solve
optimisation problems by systematically exploring possible
solutions and eliminating branches that cannot improve the
best solution found so far.

In the Fifteen Puzzle, the objective is to find the minimum
number of valid tile movements required to reach the goal
state from a given initial state.

This implementation uses Depth-First Branch and Bound with
Manhattan distance as an admissible heuristic.

## 2. Objectives

- Find the shortest solution path to the goal state.
- Reduce unnecessary exploration using pruning.
- Prevent cycles and redundant state exploration.
- Explore promising neighbouring states first.
- Track search performance statistics.
- Provide visualisation events.
- Prove optimality when the required search completes.

## 3. Algorithm Overview

The algorithm explores the state-space tree using
Depth-First Search (DFS).

Each node represents a puzzle configuration, and each
branch represents a valid tile movement.

A lower bound is calculated using the number of moves
already made and the Manhattan distance of the numbered
tiles.

Neighbouring states are explored in increasing order
of their lower bounds.

If a branch cannot produce a better solution than the
current best solution, it is pruned.

The algorithm continues searching after discovering a
solution unless optimality has already been established
or a search limit interrupts execution.

## 4. Mathematical Formulation

### 4.1 Cost Function

The lower bound is calculated using:

f(n) = g(n) + h(n)

Where:

- g(n) is the number of moves made from the initial state.
- h(n) is the Manhattan distance of the current state.
- f(n) is the lower bound on the total solution cost
  through the current path.

Each valid tile movement has a cost of one.

### 4.2 Manhattan Distance

Manhattan distance is calculated by adding the absolute
horizontal and vertical distances of each numbered tile
from its goal position.

For each numbered tile:

Distance = |current_row - goal_row|
         + |current_column - goal_column|

The total Manhattan distance is the sum of the individual
distances of all 15 numbered tiles, excluding the blank.

Manhattan distance is an admissible heuristic because
each legal move can reduce the total Manhattan distance
by at most one.

Therefore, it never overestimates the minimum remaining
number of moves.

### 4.3 Pruning Condition

Initially, the best solution cost is set to infinity.

Whenever a better solution is found, the best solution
cost is updated.

A branch is pruned when:

f(n) >= best_cost

This prevents the exploration of branches that cannot
produce a shorter solution.

### 4.4 Numerical Example

Assume that the best solution found so far requires
12 moves.

- g(n) = 7
- h(n) = 7
- f(n) = 7 + 7 = 14
- best_cost = 12

Since 14 >= 12, the current branch is pruned.

### 4.5 Lower Bound and Upper Bound

The lower bound represents the minimum possible cost
of completing a particular search path.

The upper bound is the cost of the best complete
solution discovered so far.

If the best solution cost equals the initial lower
bound, optimality is established and the search can stop.

## 5. Algorithm Pseudocode

```text
BRANCH_AND_BOUND(start_state, max_nodes)

    Validate the input board

    If the board is invalid:
        Return an invalid-board result

    Validate the node limit

    If the board is unsolvable:
        Return an unsolvable-board result

    best_cost = infinity
    best_path = empty list
    best_moves = empty list

    current_path = [start_state]
    current_moves = empty list

    visited = {start_state}
    best_known_cost[start_state] = 0

    initial_bound = ManhattanDistance(start_state)

    DFS(start_state, 0, initial_bound)

    Return the best solution and search statistics
```

### Recursive DFS Procedure

```text
DFS(state, g, bound)

    If the search has been interrupted:
        Return

    If bound >= best_cost:
        Increment pruning counter
        Return

    If state is the goal:
        best_cost = g
        Save the current path and moves
        Return

    If the node limit has been reached:
        Mark the search as interrupted
        Return

    Increment expanded node counter

    Generate neighbouring states

    Calculate lower bounds for neighbours

    Sort neighbours by increasing lower bound

    For each neighbouring state:

        If optimality is already established:
            Return

        If node limit is reached:
            Mark the search as interrupted
            Return

        Increment generated node counter

        If neighbour is in current path:
            Prune and continue

        new_g = g + 1

        If an equal or cheaper arrival is known:
            Prune and continue

        Update best-known cost

        Add neighbour to current path
        Add moved tile to current moves
        Mark neighbour as visited

        DFS(neighbour, new_g, neighbour_bound)

        Remove neighbour from current path
        Remove last move
        Remove neighbour from visited set

        Increment backtracking counter
```

## 6. Data Structures Used

| Data structure | Purpose |
|---|---|
| Tuple | Immutable puzzle board representation |
| List | Store current and best solution paths |
| List | Store tile movements |
| Set | Detect cycles in the current path |
| Dictionary | Store best-known arrival costs |
| Dictionary | Store solver results |
| Recursion stack | Perform depth-first exploration |

### 6.1 Board Representation

The puzzle is represented using a tuple of 16 integers.

The empty position is represented by zero.

Example:

```python
board = (
    1, 2, 3, 4,
    5, 6, 7, 8,
    9, 10, 11, 12,
    13, 0, 14, 15
)
```

Goal state:

```python
goal = (
    1, 2, 3, 4,
    5, 6, 7, 8,
    9, 10, 11, 12,
    13, 14, 15, 0
)
```

### 6.2 Cycle Prevention

The visited set stores states belonging to the current
search path.

If a neighbouring state already exists in this set,
the branch is pruned.

During backtracking, the corresponding state is removed
from the visited set.

### 6.3 Repeated-State Prevention

The best_known_cost dictionary stores the lowest known
cost of reaching each puzzle state.

If the same state is reached again with an equal or
greater cost, the new path is discarded.

A previously encountered state can be explored again
when a cheaper path is discovered.

## 7. Correctness and Optimality

### 7.1 Correctness of Neighbour Generation

All neighbouring puzzle states are generated using
the shared puzzle engine.

Each generated movement swaps the blank position with
a horizontally or vertically adjacent numbered tile.

Therefore, every recorded solution movement is legal.

### 7.2 Correctness of Manhattan Distance

Each numbered tile must eventually reach its goal
position.

A single move changes the position of exactly one
numbered tile by one cell.

Consequently, the Manhattan distance can decrease by
at most one per move.

If the Manhattan distance is h(n), at least h(n)
additional moves are required.

Therefore:

h(n) <= actual minimum remaining cost

This establishes the admissibility of the heuristic.

### 7.3 Correctness of Pruning

Let the current best solution cost be B.

For a search state n:

f(n) = g(n) + h(n)

Since the heuristic is admissible, every complete
solution continuing through this path has a cost
greater than or equal to f(n).

If:

f(n) >= B

then no solution through that path can improve B.

Therefore, pruning the branch is safe.

### 7.4 Correctness of Cycle Prevention

Every legal movement has a positive cost.

A path containing a cycle revisits a previous state
after performing unnecessary movements.

Removing the cycle produces a shorter path to the
same state.

Therefore, an optimal solution never requires a cycle.

### 7.5 Correctness of Repeated-State Pruning

Suppose the same state is reached through two paths
with costs g1 and g2, where g1 <= g2.

The available puzzle movements depend on the current
board configuration.

Any continuation from the more expensive arrival can
also be reached from the cheaper arrival, with cycles
removed if necessary.

Therefore, discarding the equal or more expensive
arrival cannot eliminate a strictly better solution.

### 7.6 Optimality Proof

The algorithm maintains the best complete solution
discovered during the search.

Branches are eliminated only when they cannot improve
the best solution, contain cycles or represent
non-improving repeated arrivals.

If the search completes without interruption, every
remaining candidate has been explored or safely pruned.

Therefore, no shorter solution can exist.

Optimality is also established if the best solution
cost equals the initial lower bound.

If execution is interrupted by the node limit or
Python recursion limit, optimality is not claimed.

## 8. Time and Space Complexity

Let:

- b be the maximum branching factor.
- d be the maximum search depth reached.
- V be the number of distinct states stored in
  the best-known cost dictionary.

### 8.1 Time Complexity

For a fixed 4 x 4 puzzle, each state has at most
four possible neighbouring states.

The blank position determines the branching factor.

| Blank position | Possible moves |
|---|---:|
| Corner | 2 |
| Non-corner edge | 3 |
| Interior | 4 |

The worst-case search-tree time complexity is:

O(b^d)

For the Fifteen Puzzle, b <= 4.

Therefore, a loose upper bound is:

O(4^d)

Manhattan-based pruning, cycle prevention and
repeated-state detection can reduce actual exploration.

The algorithm does not guarantee polynomial execution
time.

### 8.2 Space Complexity

The recursive search stack requires O(d) space.

The current path and visited set require O(d) space
for fixed-size boards.

The best-known cost dictionary requires O(V) space.

Therefore, the overall auxiliary space complexity is:

O(d + V)

If visualisation events are collected in a list,
additional memory proportional to the number of stored
events is required.

## 9. Solver Interface

The main solver function is:

```python
solve_branch_and_bound(start_state, max_nodes=500000)
```

The default node limit is 500000.

### Return Dictionary

| Field | Description |
|---|---|
| solved | Whether a solution was found |
| path | Sequence of puzzle states |
| moves | Sequence of moved tile numbers |
| solution_cost | Number of moves in the solution |
| nodes_generated | Initial state and neighbours considered |
| nodes_expanded | States whose neighbours were generated |
| nodes_pruned | Branches rejected by pruning checks |
| backtracks | Recursive returns followed by path restoration |
| execution_time | Execution time in seconds |
| optimal | Whether optimality was proven |
| message | Search completion or interruption details |

The path includes both the initial and final states.

When a solution exists:

```python
solution_cost == len(moves)
len(path) == len(moves) + 1
```

When no solution has been found, solution_cost is None.

## 10. Visualisation Support

The solver provides an additional function for
visualising the search process.

```python
solve_with_trace(start_state, on_event, max_nodes=500000)
```

The callback receives a dictionary whenever a
visualisation event occurs.

### 10.1 Supported Events

| Event | Description |
|---|---|
| bound | Lower-bound calculation |
| expand | State expansion |
| move | Movement into a child state |
| prune | Rejection of a branch |
| goal | Discovery of a goal state |
| best_update | Improvement of the best solution |
| backtrack | Return to a previous state |
| limit | Node-limit interruption |

### 10.2 Event Information

Each event contains:

- Event type
- Current board state
- Cost incurred, g
- Manhattan distance, h
- Lower bound, f
- Current best solution cost

Additional information may include the moved tile,
previous best cost or pruning reason.

### 10.3 Pruning Reasons

The implementation records three pruning reasons:

- Cycle detected.
- Cheaper or equal path already exists.
- Lower bound cannot improve best cost.

### 10.4 Example Usage

```python
from solvers.branch_bound import solve_with_trace

board = (
    1, 2, 3, 4,
    5, 6, 8, 11,
    9, 10, 7, 12,
    13, 14, 15, 0
)

events = []

result = solve_with_trace(board, events.append)

print(result["solution_cost"])

for event in events:
    print(
        event["event"],
        event["g"],
        event["h"],
        event["f"]
    )
```

The visualisation module can use these events to
display the search process step by step.

The normal solver interface remains unchanged.

## 11. Testing and Verification

The implementation uses Python's unittest framework.

Breadth-First Search (BFS) is used as an independent
reference search for small puzzle instances to verify
optimal solution lengths.

BFS is used only for testing.

### 11.1 Test Categories

- Lower-bound calculation
- Neighbour ordering
- Already-solved puzzles
- One-move puzzles
- Two-move puzzles
- Scrambled puzzles
- Invalid boards
- Unsolvable boards
- Node-limit handling
- Invalid node limits
- Pruning verification
- BFS optimality comparison
- Solution path validity
- Performance statistics
- Result dictionary structure
- Visualisation event generation
- Visualisation bound verification
- Goal and best-cost update events
- Pruning event verification
- Node-limit events
- Normal and traced solver consistency

### 11.2 Running the Tests

Run all available tests from the project root:

```bash
python3 -m unittest discover -s tests -v
```

Run only the Branch and Bound tests:

```bash
python3 -m unittest discover -s tests -p "test_branch_bound.py" -v
```

### 11.3 Sample Verified Puzzle

Initial board:

```text
 1   2   3   4
 5   6   8  11
 9  10   7  12
13  14  15   0
```

Observed results:

| Parameter | Value |
|---|---:|
| Initial Manhattan distance | 4 |
| Solution cost | 6 |
| BFS reference cost | 6 |
| Nodes generated | 20 |
| Nodes expanded | 6 |
| Nodes pruned | 13 |
| Backtracks | 14 |
| Optimal | True |

Solution moves:

```python
[12, 11, 8, 7, 11, 12]
```

The Branch and Bound solution cost matched the BFS
reference cost for this puzzle.

### 11.4 Visualisation Verification

The traced execution of the same puzzle produced
the following observed event counts.

| Event | Count |
|---|---:|
| Bound calculations | 20 |
| Movements | 14 |
| Backtracks | 14 |
| Pruning events | 13 |
| State expansions | 6 |
| Goal discoveries | 1 |
| Best-cost updates | 1 |
| Total | 69 |

Event counts and search statistics represent different
measurements. Lower bounds may be calculated for
neighbours before those neighbours are considered
during traversal.

## 12. Difference Between Backtracking and Branch and Bound

| Feature | Basic Backtracking | Depth-First Branch and Bound |
|---|---|---|
| Objective | Find a feasible solution | Find a minimum-cost solution |
| Search strategy | Depth-first | Depth-first |
| Heuristic | Optional | Manhattan distance |
| Pruning | Constraint violations | Bounds, cycles and repeated states |
| Best-cost tracking | Optional | Required |
| Optimality | Not guaranteed by first solution | Proven on successful completion |

## 13. Difference Between A* and Depth-First Branch and Bound

Both algorithms can use:

f(n) = g(n) + h(n)

However, their search strategies differ.

| Feature | A* | Depth-First Branch and Bound |
|---|---|---|
| Search order | Global best-first | Depth-first |
| Main mechanism | Priority queue | Recursion |
| Node selection | Lowest f in frontier | Ordered immediate neighbours |
| Pruning | Search-cost and duplicate handling | Best solution cost and duplicate handling |

The implemented solver performs recursive depth-first
search and orders only the immediate neighbouring states.

It does not use a global priority queue.

## 14. Limitations

- The Fifteen Puzzle has a large search space.
- Difficult puzzle configurations may require extensive
  exploration.
- Manhattan distance does not account for all interactions
  between tiles.
- Python recursion depth may interrupt deep searches.
- The best-known cost dictionary consumes additional memory.
- Collecting large numbers of visualisation events can
  increase memory consumption.
- Node-limit interruption prevents an optimality guarantee.
- Performance depends on the initial puzzle configuration
  and neighbour exploration order.

## 15. Conclusion

Depth-First Branch and Bound solves the Fifteen Puzzle
by combining recursive depth-first exploration with
an admissible Manhattan distance heuristic.

The implementation reduces unnecessary exploration
through lower-bound pruning, cycle prevention and
repeated-state cost tracking.

It records performance statistics, supports visualisation
and provides optimal solutions when the required search
completes successfully.

The implementation also provides explicit interruption
handling to avoid unsupported optimality claims.

## 16. Common Visualisation Event Interface

The Branch and Bound solver supports the common event
dictionary structure shared with the Backtracking solver.

### 16.1 Updated Solver Interface

```python
solve_branch_and_bound(
    start_state,
    max_nodes=500000,
    on_event=None
)
```

The optional on_event callback receives search events
during algorithm execution.

### 16.2 Common Event Structure

| Field | Description |
|---|---|
| type | Type of search event |
| state | Current puzzle configuration |
| depth | Current search depth |
| g | Number of moves performed |
| h | Manhattan distance |
| f | Lower bound calculated using g + h |
| reason | Reason associated with the event |
| solution_cost | Solution cost when applicable |
| stats | Current search statistics |

### 16.3 Supported Events

- explore
- goal
- backtrack
- prune
- bound
- best_update
- limit

### 16.4 Integration Example

```python
from solvers.branch_bound import solve_branch_and_bound

events = []

result = solve_branch_and_bound(
    board,
    on_event=events.append
)

for event in events:
    print(event["type"], event["state"])
```

### 16.5 Compatibility

Both Backtracking and Branch and Bound provide the
same event dictionary fields.

Branch and Bound additionally calculates Manhattan
distance and lower-bound values.

The previous solve_with_trace() interface remains
available for backward compatibility.
