import unittest
from unittest.mock import patch

from app import (
    average_change,
    calculate_change,
    interpret_effect,
    read_int_in_range,
    read_yes_no,
)


class TestCalculateChange(unittest.TestCase):
    def test_positive_negative_and_zero_change(self):
        self.assertEqual(calculate_change(60, 75), 15)
        self.assertEqual(calculate_change(85, 80), -5)
        self.assertEqual(calculate_change(70, 70), 0)


class TestAverageChange(unittest.TestCase):
    def test_average_of_several_students(self):
        students = [
            {"name": "Alice", "before": 60, "after": 75},
            {"name": "Bob", "before": 70, "after": 75},
        ]
        self.assertEqual(average_change(students), 10)

    def test_average_with_a_negative_change(self):
        students = [
            {"name": "Alice", "before": 60, "after": 70},
            {"name": "Bob", "before": 85, "after": 80},
        ]
        self.assertEqual(average_change(students), 2.5)

    def test_average_of_one_student(self):
        students = [{"name": "Alice", "before": 60, "after": 63}]
        self.assertEqual(average_change(students), 3)


class TestInterpretEffect(unittest.TestCase):
    def test_strong(self):
        self.assertEqual(interpret_effect(10), "Strong")
        self.assertEqual(interpret_effect(25), "Strong")

    def test_moderate(self):
        self.assertEqual(interpret_effect(5), "Moderate")
        self.assertEqual(interpret_effect(9.99), "Moderate")

    def test_weak_or_none(self):
        self.assertEqual(interpret_effect(4.99), "Weak / None")
        self.assertEqual(interpret_effect(0), "Weak / None")
        self.assertEqual(interpret_effect(-7), "Weak / None")


# Bonus: fake the keyboard with unittest.mock so input functions can be tested too.
class TestInputFunctions(unittest.TestCase):
    @patch("builtins.print")
    def test_read_int_in_range_retries_until_valid(self, _print):
        with patch("builtins.input", side_effect=["abc", "120", "-1", "70"]):
            self.assertEqual(read_int_in_range("Score: ", 0, 100), 70)

    @patch("builtins.print")
    def test_read_int_in_range_accepts_boundaries(self, _print):
        with patch("builtins.input", side_effect=["0"]):
            self.assertEqual(read_int_in_range("Score: ", 0, 100), 0)
        with patch("builtins.input", side_effect=["100"]):
            self.assertEqual(read_int_in_range("Score: ", 0, 100), 100)

    @patch("builtins.print")
    def test_read_yes_no_normalizes_and_retries(self, _print):
        with patch("builtins.input", side_effect=["maybe", "  YES "]):
            self.assertTrue(read_yes_no("More? "))
        with patch("builtins.input", side_effect=["No"]):
            self.assertFalse(read_yes_no("More? "))


if __name__ == "__main__":
    unittest.main()
