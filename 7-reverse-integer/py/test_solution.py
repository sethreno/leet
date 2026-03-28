import unittest
from solution import Solution


class TestReverse(unittest.TestCase):
    def setUp(self):
        self.s = Solution()

    def test_positive(self):
        self.assertEqual(self.s.reverse(123), 321)

    def test_negative(self):
        self.assertEqual(self.s.reverse(-123), -321)

    def test_trailing_zero(self):
        self.assertEqual(self.s.reverse(120), 21)

    def test_zero(self):
        self.assertEqual(self.s.reverse(0), 0)

    def test_overflow_positive(self):
        self.assertEqual(self.s.reverse(1534236469), 0)

    def test_overflow_negative(self):
        self.assertEqual(self.s.reverse(-9646324512), 0)

    def test_single_digit(self):
        self.assertEqual(self.s.reverse(9), 9)


if __name__ == "__main__":
    unittest.main()
