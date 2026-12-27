import unittest

from pad import SPRINGS, stiffness, press


K = stiffness()

class TestStiffness(unittest.TestCase):
    def test_spring_count(self):
        self.assertEqual(len(SPRINGS), 12)

    def test_symmetric(self):
        for i in range(7):
            for j in range(7):
                self.assertEqual(K[i][j], K[j][i])

    def test_row_sums(self):
        for row in K:
            self.assertEqual(sum(row), 1)

    def test_matches_hand_calculation(self):
        self.assertEqual(K, [
            [7, -1, -1, -1, -1, -1, -1],
            [-1, 4, -1, 0, 0, 0, -1],
            [-1, -1, 4, -1, 0, 0, 0],
            [-1, 0, -1, 4, -1, 0, 0],
            [-1, 0, 0, -1, 4, -1, 0],
            [-1, 0, 0, 0, -1, 4, -1],
            [-1, -1, 0, 0, 0, -1, 4],
        ])

    def test_press_adds_to_one(self):
        for i in range(7):
            self.assertEqual(sum(press(i)), 1)

    def test_press_ij_equals_ji(self):
        for i in range(7):
            for j in range(7):
                self.assertEqual(press(i)[j], press(j)[i])