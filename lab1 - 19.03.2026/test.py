import unittest
from zad1 import stringCalculator

class TestCase(unittest.TestCase):
    # test which returns 0 for empty string
    def test_empty_string(self):
        self.assertEqual(stringCalculator(""), 0)

    # test for single number input
    def test_one_number(self):
        self.assertEqual(stringCalculator("156"), 156 )

    # test for two numbers
    def test_two_numbers(self):
        self.assertEqual(stringCalculator("34,2"), 36 )

    # test for three numbers
    def test_three_numbers(self):
        self.assertEqual(stringCalculator("12,11,3"), 26)

    # test for four numbers
    def test_four_numbers(self):
        self.assertEqual(stringCalculator("10,20,30,1"), 61)

    # test for six numbers
    def test_six_numbers(self):
        self.assertEqual(stringCalculator("1,2,3,4,5,6"), 21)

    # test for wrong input
    def test_wrong_input(self):
        with self.assertRaises(ValueError):
            stringCalculator("44,2,a")

        with self.assertRaises(ValueError):
            stringCalculator("1,\n")

        with self.assertRaises(ValueError):
            stringCalculator(".2")

    # tests for input with \n
    def test_complicated_input(self):
        self.assertEqual(stringCalculator("1\n2,3"), 6)

    def test_complicated_input2(self):
        self.assertEqual(stringCalculator("2,2\n4,1"), 9)

    def test_complicated_input3(self):
        self.assertEqual(stringCalculator("1,4,2\n1"), 8)



if __name__ == " __main__ ":
    unittest.main ()