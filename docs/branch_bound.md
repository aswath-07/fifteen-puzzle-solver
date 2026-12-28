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
- Prove optimality when the required search completes.

## 3. Algorithm Overview

The algorithm explores the state-space tree using
Depth-First Search (DFS). Each node represents a puzzle
configuration, and each branch represents a valid tile
movement.

A lower bound is calculated for every evaluated state
using the number of moves already made and the Manhattan
distance of the numbered tiles.

If the lower bound is greater than or equal to the best
solution cost found so far, the branch is pruned.


## 4. Mathematical Formulation

The Branch and Bound algorithm uses the following
cost function to calculate the lower bound.

### 4.1 Cost Function

f(n) = g(n) + h(n)

Where:

- g(n) is the number of moves made from the initial state.
- h(n) is the Manhattan distance of the current state.
- f(n) is the lower bound on the total solution cost
  through the current state.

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

### 4.3 Pruning Condition

Initially, the best solution cost is set to infinity.

Whenever a better solution is found, the best solution
cost is updated.

A branch is pruned when:

f(n) >= best_cost

This prevents the exploration of branches that cannot
produce a shorter solution.

### 4.4 Example

Assume that the best solution found so far requires
12 moves.

- g(n) = 7
- h(n) = 6
- f(n) = 7 + 6 = 13
- best_cost = 12

Since 13 >= 12, the current branch is pruned.
