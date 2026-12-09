import unittest

from grade_tracker import calculate_grade


class TestCalculateGrade(unittest.TestCase):
    def test_typical_scores(self):
        # Pasul 1: înlocuiește skipTest cu aserțiuni pentru 95, 85, 75, 65 și 30.
        # Exemplu: self.assertEqual(calculate_grade(95), "A")
        self.skipTest("De completat: scoruri obișnuite")

    def test_grade_boundaries(self):
        # Pasul 2: verifică 0, 59, 60, 69, 70, 79, 80, 89, 90 și 100.
        # Poți folosi o listă de perechi (score, expected) și self.subTest.
        self.skipTest("De completat: limitele notelor")

    def test_scores_outside_range_raise_value_error(self):
        # Pasul 3: verifică separat că -1 și 101 ridică ValueError.
        # Folosește: with self.assertRaises(ValueError):
        self.skipTest("De completat: scoruri invalide")


if __name__ == "__main__":
    unittest.main()
