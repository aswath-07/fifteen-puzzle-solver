
import unittest

from puzzle import goal_state, get_neighbors
from solvers.backtracking import solve_backtracking


class TestBacktrackingIntegration(unittest.TestCase):

    def test_already_solved_board(self):
        board = goal_state()

        result = solve_backtracking(board)

        self.assertTrue(result["solved"])
        self.assertEqual(result["path"], [board])
        self.assertEqual(result["moves"], [])
        self.assertEqual(result["solution_cost"], 0)

    def test_one_move_solution(self):
        board = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 11, 0,
            13, 14, 15, 12
        )

        result = solve_backtracking(board, max_depth=1)

        self.assertTrue(result["solved"])
        self.assertEqual(result["solution_cost"], 1)
        self.assertEqual(result["path"][-1], goal_state())

    def test_two_move_solution(self):
        board = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 0, 12,
            13, 14, 11, 15
        )

        result = solve_backtracking(board, max_depth=2)

        self.assertTrue(result["solved"])
        self.assertEqual(result["solution_cost"], 2)
        self.assertEqual(result["path"][-1], goal_state())

    def test_unsolvable_real_board(self):
        board = (
            2, 1, 3, 4,
            5, 6, 7, 8,
            9, 10, 11, 12,
            13, 14, 15, 0
        )

        result = solve_backtracking(board)

        self.assertFalse(result["solved"])
        self.assertEqual(result["message"], "Puzzle is not solvable")

    def test_solution_contains_only_legal_moves(self):
        board = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 0, 12,
            13, 14, 11, 15
        )

        result = solve_backtracking(board, max_depth=2)

        self.assertTrue(result["solved"])

        for previous, following, moved_tile in zip(
            result["path"],
            result["path"][1:],
            result["moves"]
        ):
            legal_neighbors = get_neighbors(previous)

            self.assertIn((following, moved_tile), legal_neighbors)


if __name__ == "__main__":
    unittest.main()
