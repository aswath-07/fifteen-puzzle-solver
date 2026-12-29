import unittest

from unittest.mock import patch

from solvers.backtracking import solve_backtracking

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

    def test_simple_solution(self):

        with patch("solvers.backtracking.validate_board",
                   side_effect=mock_validate_board), \
             patch("solvers.backtracking.is_solvable",
                   side_effect=mock_is_solvable), \
             patch("solvers.backtracking.goal_state",
                   side_effect=mock_goal_state), \
             patch("solvers.backtracking.get_neighbors",
                   side_effect=mock_get_neighbors):

            result = solve_backtracking("A")

        self.assertEqual(result["path"], ["A", "D", "C"])
        self.assertEqual(result["moves"], [4, 3])
        self.assertEqual(result["solution_cost"], 2)
        self.assertTrue(result["solved"])

    def test_already_solved(self):

        with patch("solvers.backtracking.validate_board",
                   side_effect=mock_validate_board), \
             patch("solvers.backtracking.is_solvable",
                   side_effect=mock_is_solvable), \
             patch("solvers.backtracking.goal_state",
                   side_effect=mock_goal_state), \
             patch("solvers.backtracking.get_neighbors",
                   side_effect=mock_get_neighbors):

            result = solve_backtracking("C")

        self.assertTrue(result["solved"])
        self.assertEqual(result["path"], ["C"])
        self.assertEqual(result["moves"], [])
        self.assertEqual(result["solution_cost"], 0)

    def test_backtracking_from_dead_end(self):

        with patch("solvers.backtracking.validate_board",
                   side_effect=mock_validate_board), \
             patch("solvers.backtracking.is_solvable",
                   side_effect=mock_is_solvable), \
             patch("solvers.backtracking.goal_state",
                   side_effect=mock_goal_state), \
             patch("solvers.backtracking.get_neighbors",
                   side_effect=mock_get_neighbors):

            result = solve_backtracking("A")

        self.assertTrue(result["solved"])
        self.assertEqual(result["path"], ["A", "D", "C"])
        self.assertEqual(result["moves"], [4, 3])
        self.assertEqual(result["solution_cost"], 2)
        self.assertGreater(result["backtracks"], 0)

    def test_depth_limit(self):

        with patch("solvers.backtracking.validate_board",
                   side_effect=mock_validate_board), \
             patch("solvers.backtracking.is_solvable",
                   side_effect=mock_is_solvable), \
             patch("solvers.backtracking.goal_state",
                   side_effect=mock_goal_state), \
             patch("solvers.backtracking.get_neighbors",
                   side_effect=mock_get_neighbors):

            result = solve_backtracking("A", max_depth=1)

        self.assertFalse(result["solved"])
        self.assertIsNone(result["solution_cost"])
        self.assertGreater(result["nodes_pruned"], 0)

    def test_node_limit(self):

        with patch("solvers.backtracking.validate_board",
                   side_effect=mock_validate_board), \
             patch("solvers.backtracking.is_solvable",
                   side_effect=mock_is_solvable), \
             patch("solvers.backtracking.goal_state",
                   side_effect=mock_goal_state), \
             patch("solvers.backtracking.get_neighbors",
                   side_effect=mock_get_neighbors):

            result = solve_backtracking("A", max_nodes=1)

        self.assertFalse(result["solved"])
        self.assertEqual(result["message"], "Node limit reached")
        self.assertLessEqual(result["nodes_generated"], 1)

    def test_invalid_board(self):

        with patch("solvers.backtracking.validate_board",
                   return_value=False):

            result = solve_backtracking("INVALID")

        self.assertFalse(result["solved"])
        self.assertEqual(result["message"], "Invalid puzzle board")
        self.assertEqual(result["nodes_generated"], 0)


    def test_unsolvable_board(self):

        with patch("solvers.backtracking.validate_board",
                   return_value=True), \
             patch("solvers.backtracking.is_solvable",
                   return_value=False):

            result = solve_backtracking("UNSOLVABLE")

        self.assertFalse(result["solved"])
        self.assertEqual(result["message"], "Puzzle is not solvable")
        self.assertEqual(result["nodes_generated"], 0)

    def test_no_solution_within_depth(self):

        with patch("solvers.backtracking.validate_board",
                   side_effect=mock_validate_board), \
             patch("solvers.backtracking.is_solvable",
                   side_effect=mock_is_solvable), \
             patch("solvers.backtracking.goal_state",
                   side_effect=mock_goal_state), \
             patch("solvers.backtracking.get_neighbors",
                   side_effect=mock_get_neighbors):

            result = solve_backtracking("A", max_depth=0)

        self.assertFalse(result["solved"])
        self.assertEqual(result["path"], [])
        self.assertEqual(result["moves"], [])
        self.assertIsNone(result["solution_cost"])

    def test_performance_counters(self):

        with patch("solvers.backtracking.validate_board",
                   side_effect=mock_validate_board), \
             patch("solvers.backtracking.is_solvable",
                   side_effect=mock_is_solvable), \
             patch("solvers.backtracking.goal_state",
                   side_effect=mock_goal_state), \
             patch("solvers.backtracking.get_neighbors",
                   side_effect=mock_get_neighbors):

            result = solve_backtracking("A")

        self.assertEqual(result["nodes_generated"], 5)
        self.assertEqual(result["nodes_expanded"], 4)
        self.assertEqual(result["nodes_pruned"], 1)
        self.assertEqual(result["backtracks"], 2)

    def test_cycle_detection(self):

        with patch("solvers.backtracking.validate_board",
                   side_effect=mock_validate_board), \
             patch("solvers.backtracking.is_solvable",
                   side_effect=mock_is_solvable), \
             patch("solvers.backtracking.goal_state",
                   side_effect=mock_goal_state), \
             patch("solvers.backtracking.get_neighbors",
                   side_effect=mock_get_neighbors):

            result = solve_backtracking("A")

        self.assertTrue(result["solved"])
        self.assertEqual(result["path"], ["A", "D", "C"])
        self.assertGreater(result["nodes_pruned"], 0)

    def test_invalid_max_depth(self):
        with self.assertRaises(ValueError):
            solve_backtracking("A", max_depth=-1)

    def test_invalid_max_nodes(self):
        with self.assertRaises(ValueError):
            solve_backtracking("A", max_nodes=-1)