import unittest

from main import fibonacci


class TestFibonacci(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(fibonacci(0), 0)

    def test_one(self):
        self.assertEqual(fibonacci(1), 1)

    def test_seven(self):
        self.assertEqual(fibonacci(7), 13)

    def test_negative(self):
        with self.assertRaises(ValueError):
            fibonacci(-1)