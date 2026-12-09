import unittest
from unittest.mock import patch

from app import (
    SELF_STUDY,
    TUTORING,
    calculate_change,
    calculate_grade,
    compute_effect,
    interpret_effect,
    mean_change,
    read_int_in_range,
    read_yes_no,
)


class TestCalculateGrade(unittest.TestCase):
    def test_typical_scores(self):
        self.assertEqual(calculate_grade(95), "A")
        self.assertEqual(calculate_grade(85), "B")
        self.assertEqual(calculate_grade(75), "C")
        self.assertEqual(calculate_grade(65), "D")
        self.assertEqual(calculate_grade(30), "F")

    def test_boundaries(self):
        self.assertEqual(calculate_grade(100), "A")
        self.assertEqual(calculate_grade(90), "A")
        self.assertEqual(calculate_grade(89), "B")
        self.assertEqual(calculate_grade(80), "B")
        self.assertEqual(calculate_grade(79), "C")
        self.assertEqual(calculate_grade(70), "C")
        self.assertEqual(calculate_grade(69), "D")
        self.assertEqual(calculate_grade(60), "D")
        self.assertEqual(calculate_grade(59), "F")
        self.assertEqual(calculate_grade(0), "F")

    def test_invalid_scores_raise_value_error(self):
        with self.assertRaises(ValueError):
            calculate_grade(-1)
        with self.assertRaises(ValueError):
            calculate_grade(101)


class TestChangeAndEffect(unittest.TestCase):
    def setUp(self):
        self.students = [
            {"name": "Alice", "group": TUTORING, "before": 60, "after": 70},
            {"name": "Bob", "group": SELF_STUDY, "before": 80, "after": 75},
            {"name": "Carol", "group": TUTORING, "before": 50, "after": 70},
        ]

    def test_change(self):
        self.assertEqual(calculate_change(60, 70), 10)
        self.assertEqual(calculate_change(80, 75), -5)
        self.assertEqual(calculate_change(70, 70), 0)

    def test_mean_change_per_group(self):
        self.assertEqual(mean_change(self.students, TUTORING), 15)
        self.assertEqual(mean_change(self.students, SELF_STUDY), -5)

    def test_mean_change_of_missing_group_is_none(self):
        self.assertIsNone(mean_change(self.students, "unknown"))
        self.assertIsNone(mean_change([], TUTORING))

    def test_compute_effect(self):
        self.assertEqual(compute_effect(10, -5), 15)
        self.assertEqual(compute_effect(3, 3), 0)

    def test_compute_effect_is_none_when_a_group_is_missing(self):
        self.assertIsNone(compute_effect(None, -5))
        self.assertIsNone(compute_effect(10, None))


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
