"""Unit and integration tests for the Branch and Bound solver."""

import unittest
from unittest.mock import patch
from collections import deque

from puzzle import (
    goal_state,
    get_neighbors,
    manhattan_distance
)

from solvers.branch_bound import (
    calculate_lower_bound,
    get_ordered_neighbors,
    solve_branch_and_bound,
    solve_with_trace
)


def bfs_reference(start_state):
    """Find the shortest solution cost for small test puzzles."""

    goal = goal_state()
    queue = deque([(start_state, 0)])
    visited = {start_state}

    while queue:
        state, depth = queue.popleft()

        if state == goal:
            return depth

        for neighbor, tile in get_neighbors(state):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, depth + 1))

    return None


class TestBranchBound(unittest.TestCase):

    def setUp(self):

        self.goal = goal_state()

        self.one_move = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 11, 12,
            13, 14, 0, 15
        )

        self.two_moves = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 11, 12,
            13, 0, 14, 15
        )

        self.scrambled = (
            1, 2, 3, 4,
            5, 6, 8, 11,
            9, 10, 7, 12,
            13, 14, 15, 0
        )

        self.unsolvable = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 11, 12,
            13, 15, 14, 0
        )

    # Test 1: Mock lower-bound calculation
    @patch("solvers.branch_bound.manhattan_distance")
    def test_mock_lower_bound(self, mock_distance):

        mock_distance.return_value = 2

        result = calculate_lower_bound(self.two_moves, 3)

        self.assertEqual(result, 5)

    # Test 2: Actual lower-bound calculation
    def test_lower_bound(self):

        result = calculate_lower_bound(self.two_moves, 3)

        self.assertEqual(result, 5)

    # Test 3: Neighbour ordering
    def test_neighbor_ordering(self):

        neighbors = get_ordered_neighbors(self.two_moves, 0)

        distances = [
            manhattan_distance(state)
            for state, tile in neighbors
        ]

        self.assertEqual(distances, [1, 3, 3])
        self.assertEqual(neighbors[0][1], 14)

    # Test 4: Already solved puzzle
    def test_already_solved(self):

        result = solve_branch_and_bound(self.goal)

        self.assertTrue(result["solved"])
        self.assertTrue(result["optimal"])
        self.assertEqual(result["solution_cost"], 0)
        self.assertEqual(result["path"], [self.goal])
        self.assertEqual(result["moves"], [])

    # Test 5: One-move puzzle
    def test_one_move(self):

        result = solve_branch_and_bound(self.one_move)

        self.assertTrue(result["solved"])
        self.assertTrue(result["optimal"])
        self.assertEqual(result["solution_cost"], 1)
        self.assertEqual(result["moves"], [15])

    # Test 6: Two-move puzzle
    def test_two_moves(self):

        result = solve_branch_and_bound(self.two_moves)

        self.assertTrue(result["solved"])
        self.assertTrue(result["optimal"])
        self.assertEqual(result["solution_cost"], 2)
        self.assertEqual(result["moves"], [14, 15])

    # Test 7: Invalid puzzle
    def test_invalid_board(self):

        result = solve_branch_and_bound((1, 2, 3))

        self.assertFalse(result["solved"])
        self.assertFalse(result["optimal"])
        self.assertIsNone(result["solution_cost"])

    # Test 8: Unsolvable puzzle
    def test_unsolvable_board(self):

        result = solve_branch_and_bound(self.unsolvable)

        self.assertFalse(result["solved"])
        self.assertFalse(result["optimal"])
        self.assertIsNone(result["solution_cost"])

    # Test 9: Scrambled puzzle
    def test_scrambled_board(self):

        result = solve_branch_and_bound(self.scrambled)

        self.assertTrue(result["solved"])
        self.assertTrue(result["optimal"])
        self.assertEqual(result["solution_cost"], 6)

    # Test 10: Node-limit handling
    def test_node_limit(self):

        result = solve_branch_and_bound(
            self.two_moves,
            max_nodes=1
        )

        self.assertFalse(result["solved"])
        self.assertFalse(result["optimal"])
        self.assertIsNone(result["solution_cost"])
        self.assertEqual(result["nodes_generated"], 1)
        self.assertIn("Node limit", result["message"])

    # Test 11: Invalid node limits
    def test_invalid_node_limit(self):

        for limit in [0, -1, 2.5, True, None]:

            with self.subTest(limit=limit):

                result = solve_branch_and_bound(
                    self.two_moves,
                    max_nodes=limit
                )

                self.assertFalse(result["solved"])
                self.assertFalse(result["optimal"])
                self.assertIsNone(result["solution_cost"])

    # Test 12: Pruning verification
    def test_pruning(self):

        result = solve_branch_and_bound(self.scrambled)

        self.assertTrue(result["solved"])
        self.assertGreater(result["nodes_pruned"], 0)

    # Test 13: BFS optimality verification
    def test_bfs_optimality(self):

        boards = [
            self.goal,
            self.one_move,
            self.two_moves,
            self.scrambled
        ]

        for board in boards:

            with self.subTest(board=board):

                bfs_cost = bfs_reference(board)

                result = solve_branch_and_bound(board)

                self.assertTrue(result["solved"])
                self.assertTrue(result["optimal"])

                self.assertEqual(
                    result["solution_cost"],
                    bfs_cost
                )

    # Test 14: Solution path validity
    def test_solution_path(self):

        result = solve_branch_and_bound(self.scrambled)

        self.assertTrue(result["solved"])

        path = result["path"]
        moves = result["moves"]

        self.assertEqual(path[0], self.scrambled)
        self.assertEqual(path[-1], self.goal)

        self.assertEqual(len(path), len(moves) + 1)

        self.assertEqual(
            result["solution_cost"],
            len(moves)
        )

        for i in range(len(moves)):

            neighbors = get_neighbors(path[i])

            self.assertIn(
                (path[i + 1], moves[i]),
                neighbors
            )

    # Test 15: Performance statistics
    def test_statistics(self):

        result = solve_branch_and_bound(self.scrambled)

        self.assertGreater(result["nodes_generated"], 0)
        self.assertGreater(result["nodes_expanded"], 0)
        self.assertGreaterEqual(result["nodes_pruned"], 0)
        self.assertGreaterEqual(result["backtracks"], 0)
        self.assertGreaterEqual(result["execution_time"], 0)

    # Test 16: Required result dictionary fields
    def test_result_structure(self):

        result = solve_branch_and_bound(self.two_moves)

        expected_keys = {
            "solved",
            "path",
            "moves",
            "solution_cost",
            "nodes_generated",
            "nodes_expanded",
            "nodes_pruned",
            "backtracks",
            "execution_time",
            "optimal",
            "message"
        }

        self.assertEqual(set(result.keys()), expected_keys)

    # Test 17: Visualisation event generation
    def test_trace_generation(self):

        events = []

        result = solve_with_trace(
            self.scrambled, events.append
        )

        self.assertTrue(result["solved"])
        self.assertGreater(len(events), 0)

        event_types = {e["event"] for e in events}

        self.assertIn("bound", event_types)
        self.assertIn("expand", event_types)
        self.assertIn("move", event_types)
        self.assertIn("backtrack", event_types)

    # Test 18: Lower-bound event correctness
    def test_trace_bound_calculation(self):

        events = []

        solve_with_trace(self.scrambled, events.append)

        self.assertGreater(len(events), 0)

        for event in events:

            self.assertEqual(
                event["f"],
                event["g"] + event["h"]
            )

            self.assertEqual(
                event["h"],
                manhattan_distance(event["state"])
            )

    # Test 19: Goal and best-cost update events
    def test_trace_goal(self):

        events = []

        result = solve_with_trace(
            self.scrambled, events.append
        )

        goals = [
            e for e in events
            if e["event"] == "goal"
        ]

        updates = [
            e for e in events
            if e["event"] == "best_update"
        ]

        self.assertGreater(len(goals), 0)
        self.assertGreater(len(updates), 0)

        self.assertEqual(goals[-1]["state"], self.goal)

        self.assertEqual(
            updates[-1]["best_cost"],
            result["solution_cost"]
        )

    # Test 20: Pruning event verification
    def test_trace_pruning(self):

        events = []

        result = solve_with_trace(
            self.scrambled, events.append
        )

        pruned = [
            e for e in events
            if e["event"] == "prune"
        ]

        self.assertGreater(len(pruned), 0)

        self.assertEqual(
            len(pruned),
            result["nodes_pruned"]
        )

        for event in pruned:

            self.assertIn("reason", event)
            self.assertTrue(event["reason"])

            if event["reason"] == (
                "Lower bound cannot improve best cost"
            ):
                self.assertGreaterEqual(
                    event["f"],
                    event["best_cost"]
                )

    # Test 21: Node-limit event
    def test_trace_node_limit(self):

        events = []

        result = solve_with_trace(
            self.two_moves,
            events.append,
            max_nodes=1
        )

        self.assertFalse(result["solved"])
        self.assertFalse(result["optimal"])

        event_types = [e["event"] for e in events]

        self.assertIn("limit", event_types)

    # Test 22: Normal and traced solver consistency
    def test_trace_consistency(self):

        events = []

        normal = solve_branch_and_bound(self.scrambled)

        traced = solve_with_trace(
            self.scrambled, events.append
        )

        for key in normal:

            if key != "execution_time":
                self.assertEqual(
                    normal[key],
                    traced[key]
                )
                
         # Test 23: Common event dictionary structure
    def test_common_event_structure(self):

        events = []

        solve_branch_and_bound(
            self.scrambled,
            on_event=events.append
        )

        required_keys = {
            "type", "state", "depth", "g",
            "h", "f", "reason",
            "solution_cost", "stats"
        }

        self.assertGreater(len(events), 0)

        for event in events:
            self.assertEqual(set(event), required_keys)

    # Test 24: Common event cost calculation
    def test_common_event_cost(self):

        events = []

        solve_branch_and_bound(
            self.scrambled,
            on_event=events.append
        )

        self.assertGreater(len(events), 0)

        for event in events:

            self.assertEqual(event["g"], event["depth"])

            self.assertEqual(
                event["h"],
                manhattan_distance(event["state"])
            )

            self.assertEqual(
                event["f"],
                event["g"] + event["h"]
            )

    # Test 25: Common callback event types
    def test_common_event_types(self):

        events = []

        result = solve_branch_and_bound(
            self.scrambled,
            on_event=events.append
        )

        event_types = {e["type"] for e in events}

        self.assertTrue(result["solved"])
        self.assertIn("explore", event_types)
        self.assertIn("goal", event_types)
        self.assertIn("backtrack", event_types)
        self.assertIn("prune", event_types)
        self.assertIn("best_update", event_types)

    # Test 26: Event statistics
    def test_common_event_statistics(self):

        events = []

        solve_branch_and_bound(
            self.scrambled,
            on_event=events.append
        )

        expected_stats = {
            "nodes_generated",
            "nodes_expanded",
            "nodes_pruned",
            "backtracks"
        }

        self.assertGreater(len(events), 0)

        for event in events:

            self.assertEqual(
                set(event["stats"]),
                expected_stats
            )

    # Test 27: Invalid callback
    def test_invalid_callback(self):

        with self.assertRaises(TypeError):

            solve_branch_and_bound(
                self.scrambled,
                on_event=123
            )


if __name__ == "__main__":
    unittest.main()
