import unittest

from app import calculate_average, calculate_grade, find_highest


class TestCalculateGrade(unittest.TestCase):
    def test_typical_scores(self):
        self.assertEqual(calculate_grade(95), "A")
        self.assertEqual(calculate_grade(85), "B")
        self.assertEqual(calculate_grade(75), "C")
        self.assertEqual(calculate_grade(65), "D")
        self.assertEqual(calculate_grade(30), "F")

    def test_boundaries(self):
        self.assertEqual(calculate_grade(90), "A")
        self.assertEqual(calculate_grade(89), "B")
        self.assertEqual(calculate_grade(59), "F")
        self.assertEqual(calculate_grade(0), "F")
        self.assertEqual(calculate_grade(100), "A")

    def test_invalid_scores_raise_value_error(self):
        with self.assertRaises(ValueError):
            calculate_grade(-1)
        with self.assertRaises(ValueError):
            calculate_grade(101)


class TestListFunctions(unittest.TestCase):
    def test_average(self):
        self.assertEqual(calculate_average([85, 92, 78]), 85)
        self.assertEqual(calculate_average([85, 95]), 90)
        self.assertEqual(calculate_average([70]), 70)

    def test_find_highest(self):
        self.assertEqual(find_highest(["Alice", "Bob", "Carol"], [85, 92, 78]), ("Bob", 92))
        self.assertEqual(find_highest(["Alice"], [60]), ("Alice", 60))


if __name__ == "__main__":
    unittest.main()
