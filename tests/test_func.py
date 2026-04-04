from basics.functions import Func
import unittest

class TestFunc(unittest.TestCase):
    def setUp(self):
        self.f = Func()

    def test_prime_num(self):
        self.assertTrue(self.f.prime_num(7))
        self.assertFalse(self.f.prime_num(1))
        self.assertFalse(self.f.prime_num(10))
        self.assertTrue(self.f.prime_num(2))

    def test_factors_of_num(self):
        self.assertEqual(self.f.factors_of_num(6), [1, 2, 3, 6])
        self.assertEqual(self.f.factors_of_num(16), [1, 2, 4, 8, 16])
        self.assertIsNone(self.f.factors_of_num(0))

    def test_factorial_of_num(self):
        # Note: In your class code, factorial_of_num missing 'self'
        # If you add 'self' to the class, use self.f.factorial_of_num
        self.assertEqual(self.f.factorial_of_num(5), 120)
        self.assertEqual(self.f.factorial_of_num(0), 1)
        self.assertIsNone(self.f.factorial_of_num(-1))

    def test_sum_avg_max(self):
        self.assertEqual(self.f.sum_avg_max([10, 20, 30, 40]), (100, 25.0, 40))
        self.assertIsNone(self.f.sum_avg_max([]))

    def test_case_count(self):
        # Test string with mixed cases and numbers
        # Note: Ensure variable names in case_count are consistent (uppercase vs Uppercase)
        result = self.f.case_count("PyThOn 123")
        self.assertEqual(result, "Uppercase: 3, Lowercase: 3")
        self.assertIsNone(self.f.case_count("12345"))
        self.assertIsNone(self.f.case_count(None))

    def test_sum_of_arbitrary_nums(self):
        self.assertEqual(self.f.sum_of_arbitrary_nums(1, 2, 3, 4), 10)
        self.assertEqual(self.f.sum_of_arbitrary_nums(5), 5)
        self.assertIsNone(self.f.sum_of_arbitrary_nums())

if __name__ == '__main__':
    unittest.main()
