import unittest
import math
from main import add, subtract, my_sin, my_sqrt

class TestCalculator(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-2, -3), -5)

    def test_subtraction(self):
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(5, 10), -5)

    def test_sin(self):
        self.assertAlmostEqual(my_sin(0), 0)
        self.assertAlmostEqual(my_sin(math.pi / 2), 1)

    def test_sqrt(self):
        self.assertEqual(my_sqrt(9), 3)
        self.assertEqual(my_sqrt(16), 4)

if __name__ == '__main__':
    unittest.main()