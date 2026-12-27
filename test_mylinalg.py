import unittest

from mylinalg import det, solve
from pad import stiffness


def multiply(a, u):
    return [sum(x * y for x, y in zip(row, u)) for row in a]


class TestSolve(unittest.TestCase):
    def check(self, a, b):
        self.assertEqual(multiply(a, solve(a, b)), b)

    def test_matches_hand_calculation(self):
        self.assertEqual(solve([[2, 1], [1, 3]], [5, 5]), [2, 1])

    def test_three_by_three(self):
        self.check([[2, 1, 1], [2, 4, 2], [4, 8, 7]], [4, 8, 19])

    def test_zero_pivot(self):
        self.check([[0, 1], [1, 1]], [1, 3])

    def test_pad(self):
        self.check(stiffness(), [1, 2, 3, 4, 5, 6, 7])

    def test_value_error(self):
        with self.assertRaises(ValueError):
            solve([[1, 2], [3, 6]], [0, 0])


class TestDet(unittest.TestCase):
    def test_matches_hand_calculation(self):
        self.assertEqual(det([[2, 1], [1, 3]]), 5)

    def test_swap_reverses_sign(self):
        self.assertEqual(det([[1, 3], [2, 1]]), -5)

    def test_zero_pivot(self):
        self.assertEqual(det([[0, 1], [1, 0]]), -1)

    def test_no_single_answer(self):
        self.assertEqual(det([[1, 2], [2, 4]]), 0)
