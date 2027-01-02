
# Fifteen Puzzle Solver and Algorithm Comparison System

A Python-based Design and Analysis of Algorithms (DAA) project
implementing the classic 4x4 Fifteen Puzzle using Backtracking
and Branch and Bound algorithms.

The system provides puzzle solving, interactive visualization,
performance comparison and automated benchmarking.

## 1. Project Overview

The Fifteen Puzzle consists of 15 numbered tiles and one empty
space arranged in a 4x4 grid.

The objective is to rearrange the tiles into their correct order
by sliding adjacent tiles into the empty space.

The empty space is represented by 0.

### Goal State

| 1  | 2  | 3  | 4  |
|----|----|----|----|
| 5  | 6  | 7  | 8  |
| 9  | 10 | 11 | 12 |
| 13 | 14 | 15 | 0  |

## 2. Project Objectives

- Implement the Fifteen Puzzle using search algorithms.
- Compare Backtracking and Branch and Bound.
- Analyze execution time and search efficiency.
- Evaluate solution cost and optimality certification.
- Visualize the solution path and internal search process.
- Validate the system using automated and manual testing.

## 3. Algorithms

### Backtracking

- Uses Depth-First Search.
- Explores possible puzzle states recursively.
- Backtracks when a search branch cannot continue.
- Supports depth and node limits.
- Does not use heuristic evaluation.
- Does not certify optimality in the current implementation.

### Branch and Bound

- Uses Depth-First Branch and Bound.
- Uses Manhattan distance as a heuristic.
- Calculates the lower bound using f = g + h.
- Prunes branches that cannot improve the best known solution.
- Can certify solution optimality when the required search
  conditions are satisfied.

Where:

- g = Cost from the initial state.
- h = Estimated remaining cost.
- f = Estimated total solution cost.

## 4. Features

### Puzzle Management

- Manual puzzle input.
- Random solvable puzzle generation.
- Board validation.
- Solvability checking.

### Command-Line Interface

- Algorithm selection.
- Step-by-step solution display.
- Performance statistics.

### Graphical User Interface

- Interactive 4x4 puzzle board.
- Algorithm selection.
- Puzzle solving.
- Previous and Next solution navigation.
- Automatic solution playback.
- Play and Pause controls.
- Performance metrics table.

### Algorithm Comparison Dashboard

- Side-by-side algorithm comparison.
- Execution time bar chart.
- Search nodes comparison chart.
- Performance analysis summary.
- Solution cost and optimality comparison.

### Search Process Visualization

- Recorded search event playback.
- Colour-coded search events.
- Search depth and cost information.
- Heuristic and bound information.
- Node generation and expansion statistics.
- Backtracking and pruning statistics.
- Previous, Next, Play and Pause controls.

### Automated Benchmarking

- Multiple predefined test puzzles.
- Repeated algorithm executions.
- Average, median, minimum and maximum execution times.
- Search efficiency and solution quality analysis.

## 5. Project Structure

```text
fifteen-puzzle-solver/
|
|-- README.md
|-- main.py
|-- gui.py
|-- puzzle.py
|-- benchmark.py
|-- search_visualizer.py
|
|-- solvers/
|   |-- __init__.py
|   |-- backtracking.py
|   |-- branch_bound.py
|
|-- tests/
|   |-- test_application.py
|   |-- test_backtracking.py
|   |-- test_backtracking_integration.py
|   |-- test_branch_bound.py
|   |-- test_puzzle.py
|
|-- docs/
|   |-- interfaces.md
|   |-- branch_bound.md
|
|-- visualisation/
|   |-- __init__.py
|
|-- .gitignore
```

| File | Description |
|------|-------------|
| puzzle.py | Puzzle representation and board logic |
| backtracking.py | Backtracking algorithm |
| branch_bound.py | Branch and Bound algorithm |
| main.py | Command-line application |
| gui.py | Tkinter GUI and comparison dashboard |
| benchmark.py | Performance evaluation |
| search_visualizer.py | Search process visualization |
| tests/ | Unit and integration tests |
| docs/ | Design documentation and shared interfaces |
| visualisation/ | Visualization package scaffold |

## 6. Technologies Used

- Python 3
- Tkinter
- Tkinter ttk
- Tkinter Canvas
- Python unittest
- Git and GitHub
- Visual Studio Code

## 7. Installation

Clone the repository:

```bash
git clone https://github.com/aswath-07/fifteen-puzzle-solver.git
cd fifteen-puzzle-solver
```

Ensure Python 3 and Tkinter are installed.

Verify Python:

```bash
python --version
```

Verify Tkinter:

```bash
python -m tkinter
```

## 8. Running the Application

### Command-Line Interface

```bash
python main.py
```

### Graphical User Interface

```bash
python gui.py
```

### Automated Benchmark

```bash
python benchmark.py
```

### Automated Tests

```bash
python -m unittest discover -s tests -v
```

These commands require the integrated project files to be
available on the currently checked-out branch.

## 9. Performance Metrics

The system records the following metrics:

| Metric | Description |
|--------|-------------|
| Solved | Whether a solution was found |
| Solution cost | Number of moves in the solution |
| Nodes generated | States generated by the solver |
| Nodes expanded | States expanded during search |
| Nodes pruned | States or branches rejected |
| Backtracks | Recorded backtracking operations |
| Execution time | Time taken by the solver |
| Optimality | Whether optimality was certified |

## 10. Benchmark Methodology

The automated benchmark uses:

- Five predefined test puzzles.
- Ten repetitions per algorithm per puzzle.
- Two search algorithms.
- 100 total algorithm executions.
- A maximum node limit of 100,000 per solver.
- A maximum Backtracking depth of 5.
- Alternating algorithm execution order.
- No visualization callbacks during benchmarking.

Branch and Bound does not receive an explicit depth limit.

### Benchmark Limitations

- Results apply only to the selected test puzzles.
- Execution times may vary between runs.
- Node counting definitions may differ between algorithms.
- Solver depth restrictions are not identical.
- Failure within a search limit does not prove unsolvability.
- A solution without optimality certification is not
  necessarily non-optimal.

### Experimental Benchmark Results

The following results were recorded during a benchmark
of five predefined puzzles with ten repetitions per
algorithm per puzzle.

#### Average Execution Time

| Test Puzzle | Backtracking (ms) | Branch and Bound (ms) |
|-------------|------------------:|----------------------:|
| Already Solved | 0.0243 | 0.0407 |
| One Move | 0.5775 | 0.0908 |
| Two Moves | 0.8190 | 0.1640 |
| Three Moves | 0.4867 | 0.1796 |
| Four Moves | 1.1802 | 0.2224 |

#### Search Efficiency

| Test Puzzle | BT Generated | BB Generated | BT Expanded | BB Expanded |
|-------------|-------------:|-------------:|------------:|------------:|
| Already Solved | 0 | 1 | 0 | 0 |
| One Move | 147 | 2 | 47 | 1 |
| Two Moves | 164 | 3 | 52 | 2 |
| Three Moves | 129 | 4 | 39 | 3 |
| Four Moves | 84 | 5 | 26 | 4 |

BT = Backtracking

BB = Branch and Bound

Node values represent averages across ten repetitions.

#### Solution Quality

| Metric | Backtracking | Branch and Bound |
|--------|-------------:|-----------------:|
| Total Executions | 50 | 50 |
| Successful Executions | 50 | 50 |
| Success Rate | 100% | 100% |
| Optimality Certified | 0/50 | 50/50 |

Both algorithms returned equal solution costs for all
five selected test puzzles.

#### Experimental Observations

- Both algorithms successfully solved all selected puzzles.
- Branch and Bound recorded lower average execution times
  for all four unsolved test puzzles.
- Backtracking was slightly faster for the already solved
  puzzle.
- Branch and Bound reported fewer generated and expanded
  nodes for the four unsolved puzzles.
- Manhattan distance helps Branch and Bound guide its search
  and evaluate lower bounds.
- Branch and Bound certified optimality in all 50 executions.
- Backtracking returned equal solution costs but did not
  certify optimality.

These observations apply only to the selected puzzles
and benchmark conditions. They do not establish that one
algorithm is universally faster than the other.

## 11. Testing and Validation

The integrated project successfully passed 72 automated tests
during development.

Testing includes:

- Board validation.
- Solvability checking.
- Algorithm correctness.
- Application integration.
- Solution path validation.
- Search limit handling.
- Benchmark integration.

Manual GUI testing was also completed for puzzle input,
solution playback, performance comparison and search
visualization.

## 12. Team Contributions

This project is developed collaboratively using individual
GitHub feature branches.

| Member | Responsibility |
|--------|----------------|
| Member 1 | Puzzle engine, validation and board operations |
| Member 2 | Backtracking algorithm and related tests |
| Member 3 | Branch and Bound algorithm and related tests |
| Member 4 | CLI, GUI, solver integration, benchmarking, comparison dashboard, search visualization, application testing and documentation |

Each member's individual contribution is maintained through
Git commit history and feature branches.

See [Shared Interfaces](docs/interfaces.md) for the common
function contracts and return formats.

See [Branch and Bound Documentation](docs/branch_bound.md)
for additional algorithm documentation.


## Application Screenshots

### 1. Main Application Interface

The graphical interface supports manual puzzle input,
random puzzle generation, algorithm selection and
performance metrics.

![Main Application](screenshots/main.png)

### 2. Solution Playback

Users can navigate through the solution using Previous,
Next, Play and Pause controls.

![Solution Playback](screenshots/solution_playback.png)

### 3. Algorithm Performance Comparison

The comparison dashboard displays execution time,
search efficiency, solution cost and graphical comparisons.

![Algorithm Comparison](screenshots/Algo_comp.png)

### 4. Search Process Visualization

The search visualizer displays captured search events,
puzzle states, heuristic values, node statistics
and event playback controls.

![Search Visualization](screenshots/search_visual.png)


## 13. Conclusion

The Fifteen Puzzle Solver demonstrates the practical
implementation and comparison of two search algorithms.

The application combines algorithm execution, graphical
visualization, performance analysis and systematic testing
to support the study of Design and Analysis of Algorithms.
