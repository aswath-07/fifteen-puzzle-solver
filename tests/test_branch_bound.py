"""Unit tests for the Branch and Bound solver."""

import unittest
from unittest.mock import patch

from solvers.branch_bound import (
    calculate_lower_bound,
    get_ordered_neighbors,
    solve_branch_and_bound
)


class TestBranchBound(unittest.TestCase):

    def setUp(self):
        self.goal = tuple(range(1, 16)) + (0,)

        self.board = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 11, 12,
            13, 0, 14, 15
        )

    @patch("solvers.branch_bound.manhattan_distance")
    def test_lower_bound(self, mock_distance):
        mock_distance.return_value = 2

        result = calculate_lower_bound(self.board, 3)

        self.assertEqual(result, 5)

    @patch("solvers.branch_bound.validate_board")
    def test_invalid_board(self, mock_validate):
        mock_validate.return_value = False

        result = solve_branch_and_bound((1, 2, 3))

        self.assertFalse(result["solved"])
        self.assertFalse(result["optimal"])
        self.assertIsNone(result["solution_cost"])

    @patch("solvers.branch_bound.is_solvable")
    @patch("solvers.branch_bound.validate_board")
    def test_unsolvable_board(self, mock_validate, mock_solvable):
        mock_validate.return_value = True
        mock_solvable.return_value = False

        unsolvable = tuple(range(1, 14)) + (15, 14, 0)

        result = solve_branch_and_bound(unsolvable)

        self.assertFalse(result["solved"])
        self.assertFalse(result["optimal"])
        self.assertIsNone(result["solution_cost"])

    @patch("solvers.branch_bound.goal_state")
    @patch("solvers.branch_bound.is_solvable")
    @patch("solvers.branch_bound.validate_board")
    def test_already_solved(self, mock_validate, mock_solvable,
                            mock_goal):
        mock_validate.return_value = True
        mock_solvable.return_value = True
        mock_goal.return_value = self.goal

        result = solve_branch_and_bound(self.goal)

        self.assertTrue(result["solved"])
        self.assertTrue(result["optimal"])
        self.assertEqual(result["solution_cost"], 0)
        self.assertEqual(result["path"], [self.goal])
        self.assertEqual(result["moves"], [])
    @patch("solvers.branch_bound.get_neighbors")
    @patch("solvers.branch_bound.manhattan_distance")
    def test_neighbor_ordering(self, mock_distance,
                               mock_neighbors):

        state1 = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 0, 11, 12,
            13, 10, 14, 15
        )

        state2 = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 11, 12,
            0, 13, 14, 15
        )

        state3 = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 11, 12,
            13, 14, 0, 15
        )

        mock_neighbors.return_value = [
            (state1, 10),
            (state2, 13),
            (state3, 14)
        ]

        distances = {
            state1: 3,
            state2: 3,
            state3: 1
        }

        mock_distance.side_effect = lambda state: distances[state]

        result = get_ordered_neighbors(self.board, 0)

        self.assertEqual(result, [
            (state3, 14),
            (state1, 10),
            (state2, 13)
        ])

    @patch("solvers.branch_bound.manhattan_distance")
    @patch("solvers.branch_bound.goal_state")
    @patch("solvers.branch_bound.is_solvable")
    @patch("solvers.branch_bound.validate_board")
    def test_search_initialization(self, mock_validate,
                                   mock_solvable, mock_goal,
                                   mock_distance):

        mock_validate.return_value = True
        mock_solvable.return_value = True
        mock_goal.return_value = self.goal
        mock_distance.return_value = 2

        result = solve_branch_and_bound(self.board)

        self.assertFalse(result["solved"])
        self.assertFalse(result["optimal"])
        self.assertEqual(result["nodes_generated"], 1)
        self.assertIsNone(result["solution_cost"])
        mock_distance.assert_called_once_with(self.board)


if __name__ == "__main__":
    unittest.main()
