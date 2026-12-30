
import unittest
from unittest.mock import patch

from solvers.backtracking import solve_backtracking


# Mock puzzle engine functions

def mock_validate_board(board):
    return True


def mock_is_solvable(board):
    return True


def mock_goal_state():
    return "C"


def mock_get_neighbors(board):
    connections = {
        "A": [("B", 1), ("D", 4)],
        "B": [("A", 1), ("X", 2)],
        "X": [],
        "D": [("C", 3)],
        "C": []
    }

    return connections[board]


class TestBacktracking(unittest.TestCase):

    # Helper method to run the solver with the mock graph

    def run_with_mock_graph(self, **kwargs):
        with patch(
            "solvers.backtracking.validate_board",
            side_effect=mock_validate_board
        ), patch(
            "solvers.backtracking.is_solvable",
            side_effect=mock_is_solvable
        ), patch(
            "solvers.backtracking.goal_state",
            side_effect=mock_goal_state
        ), patch(
            "solvers.backtracking.get_neighbors",
            side_effect=mock_get_neighbors
        ):

            return solve_backtracking("A", **kwargs)

    # Callback tests

    def test_explore_and_goal_events(self):
        events = []

        result = self.run_with_mock_graph(on_event=events.append)

        event_types = [event["type"] for event in events]

        self.assertIn("explore", event_types)
        self.assertIn("goal", event_types)
        self.assertTrue(result["solved"])

    def test_backtrack_event(self):
        events = []

        self.run_with_mock_graph(on_event=events.append)

        event_types = [event["type"] for event in events]

        self.assertIn("backtrack", event_types)

    def test_event_contains_all_required_fields(self):
        events = []

        self.run_with_mock_graph(on_event=events.append)

        required_fields = {
            "type",
            "state",
            "depth",
            "g",
            "h",
            "f",
            "reason",
            "solution_cost",
            "stats"
        }

        for event in events:
            self.assertEqual(set(event.keys()), required_fields)
            self.assertIsNone(event["h"])
            self.assertIsNone(event["f"])
            self.assertEqual(
                set(event["stats"].keys()),
                {
                    "nodes_generated",
                    "nodes_expanded",
                    "nodes_pruned",
                    "backtracks"
                }
            )

    def test_solver_works_without_callback(self):
        result = self.run_with_mock_graph()

        self.assertTrue(result["solved"])
        self.assertEqual(result["solution_cost"], 2)

    # Original Backtracking tests

    def test_simple_solution(self):
        result = self.run_with_mock_graph()

        self.assertEqual(result["path"], ["A", "D", "C"])
        self.assertEqual(result["moves"], [4, 3])
        self.assertEqual(result["solution_cost"], 2)
        self.assertTrue(result["solved"])

    def test_already_solved(self):
        with patch(
            "solvers.backtracking.validate_board",
            side_effect=mock_validate_board
        ), patch(
            "solvers.backtracking.is_solvable",
            side_effect=mock_is_solvable
        ), patch(
            "solvers.backtracking.goal_state",
            side_effect=mock_goal_state
        ), patch(
            "solvers.backtracking.get_neighbors",
            side_effect=mock_get_neighbors
        ):
            result = solve_backtracking("C")

        self.assertTrue(result["solved"])
        self.assertEqual(result["path"], ["C"])
        self.assertEqual(result["moves"], [])
        self.assertEqual(result["solution_cost"], 0)

    def test_backtracking_from_dead_end(self):
        result = self.run_with_mock_graph()

        self.assertTrue(result["solved"])
        self.assertEqual(result["path"], ["A", "D", "C"])
        self.assertEqual(result["moves"], [4, 3])
        self.assertEqual(result["solution_cost"], 2)
        self.assertGreater(result["backtracks"], 0)

    def test_depth_limit(self):
        result = self.run_with_mock_graph(max_depth=1)

        self.assertFalse(result["solved"])
        self.assertIsNone(result["solution_cost"])
        self.assertGreater(result["nodes_pruned"], 0)

    def test_node_limit(self):
        result = self.run_with_mock_graph(max_nodes=1)

        self.assertFalse(result["solved"])
        self.assertEqual(result["message"], "Node limit reached")
        self.assertLessEqual(result["nodes_generated"], 1)

    def test_invalid_board(self):
        with patch(
            "solvers.backtracking.validate_board",
            return_value=False
        ):
            result = solve_backtracking("INVALID")

        self.assertFalse(result["solved"])
        self.assertEqual(result["message"], "Invalid puzzle board")
        self.assertEqual(result["nodes_generated"], 0)

    def test_unsolvable_board(self):
        with patch(
            "solvers.backtracking.validate_board",
            return_value=True
        ), patch(
            "solvers.backtracking.is_solvable",
            return_value=False
        ):
            result = solve_backtracking("UNSOLVABLE")

        self.assertFalse(result["solved"])
        self.assertEqual(result["message"], "Puzzle is not solvable")
        self.assertEqual(result["nodes_generated"], 0)

    def test_no_solution_within_depth(self):
        result = self.run_with_mock_graph(max_depth=0)

        self.assertFalse(result["solved"])
        self.assertEqual(result["path"], [])
        self.assertEqual(result["moves"], [])
        self.assertIsNone(result["solution_cost"])

    def test_performance_counters(self):
        result = self.run_with_mock_graph()

        self.assertEqual(result["nodes_generated"], 5)
        self.assertEqual(result["nodes_expanded"], 4)
        self.assertEqual(result["nodes_pruned"], 1)
        self.assertEqual(result["backtracks"], 2)

    def test_cycle_detection(self):
        result = self.run_with_mock_graph()

        self.assertTrue(result["solved"])
        self.assertEqual(result["path"], ["A", "D", "C"])
        self.assertGreater(result["nodes_pruned"], 0)

    def test_invalid_max_depth(self):
        with self.assertRaises(ValueError):
            solve_backtracking("A", max_depth=-1)

    def test_invalid_max_nodes(self):
        with self.assertRaises(ValueError):
            solve_backtracking("A", max_nodes=-1)

    def test_event_sequence(self):
        events = []

        self.run_with_mock_graph(on_event=events.append)

        actual_sequence = [
            (event["type"], event["state"])
            for event in events
        ]

        expected_sequence = [
            ("explore", "A"),
            ("explore", "B"),
            ("explore", "X"),
            ("backtrack", "X"),
            ("backtrack", "B"),
            ("explore", "D"),
            ("explore", "C"),
            ("goal", "C")
        ]

        self.assertEqual(actual_sequence, expected_sequence)


if __name__ == "__main__":
    unittest.main()
