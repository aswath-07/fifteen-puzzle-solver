
import unittest

from puzzle import (
    goal_state,
    validate_board,
    is_solvable,
    get_neighbors,
    manhattan_distance
)


class TestPuzzleEngine(unittest.TestCase):

    # 1. Test goal_state()
    def test_goal_state(self):
        expected = (
            1, 2, 3, 4,
            5, 6, 7, 8,
            9, 10, 11, 12,
            13, 14, 15, 0
        )
        self.assertEqual(goal_state(), expected)

    # 2. Test validate_board()
    def test_valid_board(self):
        self.assertTrue(validate_board(goal_state()))

    def test_invalid_board_duplicate(self):
        board = (1, 1, 3, 4, 5, 6, 7, 8,
                 9, 10, 11, 12, 13, 14, 15, 0)
        self.assertFalse(validate_board(board))

    def test_invalid_board_wrong_length(self):
        self.assertFalse(validate_board((1, 2, 3, 0)))

    def test_invalid_board_list(self):
        self.assertFalse(validate_board([1, 2, 3, 0]))

    # 3. Test is_solvable()
    def test_solved_board_is_solvable(self):
        self.assertTrue(is_solvable(goal_state()))

    def test_unsolvable_board(self):
        board = (2, 1, 3, 4, 5, 6, 7, 8,
                 9, 10, 11, 12, 13, 14, 15, 0)
        self.assertFalse(is_solvable(board))

    def test_invalid_board_raises_error(self):
        with self.assertRaises(ValueError):
            is_solvable((1, 2, 3))

    # 4. Test get_neighbors()
    def test_goal_state_neighbors(self):
        neighbors = get_neighbors(goal_state())

        self.assertEqual(len(neighbors), 2)
        self.assertEqual(neighbors[0][1], 12)
        self.assertEqual(neighbors[1][1], 15)

    def test_center_blank_has_four_neighbors(self):
        board = (1, 2, 3, 4,
                 5, 0, 6, 7,
                 8, 9, 10, 11,
                 12, 13, 14, 15)

        self.assertEqual(len(get_neighbors(board)), 4)

    def test_invalid_board_neighbors_raises_error(self):
        with self.assertRaises(ValueError):
            get_neighbors((1, 2, 3))

    # 5. Test manhattan_distance()
    def test_goal_distance_is_zero(self):
        self.assertEqual(manhattan_distance(goal_state()), 0)

    def test_scrambled_board_distance(self):
        board = (2, 1, 3, 4, 5, 6, 7, 8,
                 9, 10, 11, 12, 13, 14, 15, 0)

        self.assertEqual(manhattan_distance(board), 2)

    def test_invalid_board_distance_raises_error(self):
        with self.assertRaises(ValueError):
            manhattan_distance((1, 2, 3))


if __name__ == "__main__":
    unittest.main()
