import unittest
import puzzle
from main import run_solver
from main import generate_puzzle, run_solver
from solvers.backtracking import solve_backtracking
from solvers.branch_bound import solve_branch_and_bound

class TestApplication(unittest.TestCase):

    def test_generated_board_is_valid(self):
        board = generate_puzzle(5)

        self.assertTrue(puzzle.validate_board(board))

    def test_generated_board_is_solvable(self):
        board = generate_puzzle(5)

        self.assertTrue(puzzle.is_solvable(board))

    def test_generated_board_length(self):
        board = generate_puzzle(5)

        self.assertEqual(len(board), 16)

    def test_generated_board_type(self):
        board = generate_puzzle(5)

        self.assertIsInstance(board, tuple)

    def test_zero_move_generation(self):
        board = generate_puzzle(0)

        self.assertEqual(board, puzzle.goal_state())

    def test_multiple_generated_boards(self):
        for _ in range(20):
            board = generate_puzzle(5)

            self.assertTrue(puzzle.validate_board(board))
            self.assertTrue(puzzle.is_solvable(board))

class TestSolutionPath(unittest.TestCase):

    def test_solution_paths(self):
        board = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 11, 12,
            13, 0, 14, 15
        )

        for algorithm in ("backtracking", "branch_bound"):
            with self.subTest(algorithm=algorithm):

                result = run_solver(board, algorithm)

                self.assertTrue(result["solved"])

                path = result["path"]
                moves = result["moves"]

                self.assertEqual(path[0], board)
                self.assertEqual(path[-1], puzzle.goal_state())

                self.assertEqual(
                    len(path) - 1,
                    result["solution_cost"]
                )

                self.assertEqual(
                    len(moves),
                    result["solution_cost"]
                )

                for i in range(len(path) - 1):

                    neighbors = puzzle.get_neighbors(path[i])

                    self.assertIn(
                        (path[i + 1], moves[i]),
                        neighbors
                    )
class TestSearchLimits(unittest.TestCase):

    def test_backtracking_depth_limit(self):
        board = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 11, 12,
            13, 0, 14, 15
        )

        result = solve_backtracking(
            board,
            max_depth=1,
            max_nodes=100000
        )

        self.assertFalse(result["solved"])
        self.assertFalse(result["optimal"])
        self.assertTrue(result["message"])

    def test_branch_bound_node_limit(self):
        board = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 11, 12,
            13, 0, 14, 15
        )

        result = solve_branch_and_bound(
            board,
            max_nodes=1
        )

        self.assertFalse(result["solved"])
        self.assertFalse(result["optimal"])
        self.assertTrue(result["message"])
if __name__ == "__main__":
    unittest.main()