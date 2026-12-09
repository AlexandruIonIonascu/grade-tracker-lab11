import unittest

from app_solved import calculate_average, calculate_grade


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


class TestCalculateAverage(unittest.TestCase):
    def test_average(self):
        self.assertEqual(calculate_average([85, 92, 78]), 85)
        self.assertEqual(calculate_average([85, 95]), 90)
        self.assertEqual(calculate_average([70]), 70)


if __name__ == "__main__":
    unittest.main()
