import unittest

from grade_tracker import calculate_change, calculate_grade, interpret_difference, mean_change


class TestGradeTracker(unittest.TestCase):
    def test_grade_scores_and_boundaries(self):
        # Pasul 1: înlocuiește skipTest cu aserțiuni pentru fiecare notă.
        # Verifică și 0, 59, 60, 69, 70, 79, 80, 89, 90 și 100.
        # Exemplu: self.assertEqual(calculate_grade(90), "A")
        self.skipTest("De completat: note și limite")

    def test_invalid_grade_scores(self):
        # Pasul 2: verifică separat că -1 și 101 ridică ValueError.
        # Folosește: with self.assertRaises(ValueError):
        self.skipTest("De completat: scoruri invalide")

    def test_change(self):
        # Pasul 3: verifică 60 -> 70, 80 -> 75 și o schimbare zero.
        self.skipTest("De completat: schimbări")

    def test_mean_change_by_group(self):
        # Pasul 4: construiește o listă cu cel puțin doi studenți în A
        # și unul în B. Verifică media fiecărui grup și None pentru un grup absent.
        self.skipTest("De completat: mediile grupurilor")

    def test_interpret_difference_boundaries(self):
        # Pasul 5: verifică valori sub 5, exact 5, sub 10 și exact 10.
        # Include o diferență negativă.
        self.skipTest("De completat: interpretare și limite")


if __name__ == "__main__":
    unittest.main()
