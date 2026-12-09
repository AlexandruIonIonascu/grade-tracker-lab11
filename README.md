# Lab 11 — Grade Tracker: ghid pas cu pas

Cerința: `EXERCISE.md`. Scrii aplicația live în `app.py` și testele în `tests.py`; soluția completă e în `app_solved.py` și `tests_solved.py`.

## Pasul 1 — Cerința și funcțiile de bază

Citiți împreună `EXERCISE.md`. `app.py` e gol: scrii totul în fața lor.

Începem cu cele două funcții de bază, deasupra lui `main()`:

```python
def calculate_grade(score):
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100.")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def display_report(name, score, grade):
    print("\nGrade Report:")
    print(f"Name: {name}")
    print(f"Score: {score}")
    print(f"Grade: {grade}")
```

Explică:

- `calculate_grade` **returnează**, `display_report` **afișează**; prima o putem testa, a doua doar o citim pe ecran.
- Intervalul se verifică **primul** (`raise`), altfel `-5` ar primi `F`. Pragurile se verifică descrescător: primul `if` care se potrivește returnează.

Verifică temporar în `main()`: `display_report("Alice", 85, calculate_grade(85))`. **Întreabă:** „Ce se afișează pentru `calculate_grade(90)`? Dar pentru 89?” Apoi șterge linia de test.

**Întreabă:** „Ce poate merge prost când citim scorul cu `int(input(...))`?” (text care nu e număr → `ValueError`; număr bun, dar în afara lui `0–100` → nu e eroare Python, e regula noastră.) Asta e pasul următor.

## Pasul 2 — Validarea

Scrie funcția deasupra lui `main()`:

```python
def read_int_in_range(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid whole number.")
        else:
            if low <= value <= high:
                return value
            print(f"Invalid number! Please enter a number between {low} and {high}.")
```

Cere-le să urmărească pe hârtie intrările `eighty-five`, `110`, `85` pentru `read_int_in_range("Score: ", 0, 100)`:

| Intrare | Ce se întâmplă |
| --- | --- |
| `eighty-five` | `int` ridică `ValueError` → `except` → mesaj, bucla reia |
| `110` | `int` reușește → `else`; în afara intervalului → mesaj, bucla reia |
| `85` | `int` reușește → `else`; în interval → `return 85` |

Explică:

- `try` conține doar linia care poate eșua; `except ValueError` prinde doar eroarea așteptată.
- `else` rulează **doar dacă `try` a reușit**; verificarea intervalului e logică de succes.
- `while True` + `return`: `return` e singura ieșire din buclă.
- `low` și `high` sunt parametri, deci o folosim și pentru numărul de studenți (`1–100`).

Verifică temporar în `main()`: `print(read_int_in_range("Score: ", 0, 100))` și tastează `abc`, `110`, `-1`, `100`, `0`. Apoi șterge linia; o folosim în pasul următor.

## Pasul 3 — `for` și liste

Scrie `main()` (înlocuiește conținutul de test):

```python
def main():
    number_of_students = read_int_in_range("How many students do you want to enter? ", 1, 100)

    scores = []
    for _ in range(number_of_students):
        print()
        name = input("Enter student's name: ")
        score = read_int_in_range(f"Enter {name}'s score: ", 0, 100)
        scores.append(score)
        display_report(name, score, calculate_grade(score))
```

Explică:

- `range(number_of_students)` repetă corpul de atâtea ori; nu avem nevoie de contor, deci `_`. Aici știm numărul din start, de aceea `for` și nu `while`.
- O **listă** păstrează mai multe valori într-o singură variabilă, în ordinea adăugării. Indexarea începe de la `0`: `scores[0]` e primul scor, `scores[1]` al doilea; `len(scores)` e numărul de elemente.
- `scores = []` creează o listă goală **înainte** de buclă; în buclă s-ar goli la fiecare tură.
- `.append(score)` adaugă la sfârșit.
- Aceeași funcție de citire, două utilizări.

**Checkpoint:** rulează cu 2 studenți; la final pune temporar `print(scores)`. **Întreabă:** „Ce conține `scores[1]`?”

## Pasul 4 — Sumarul

Deasupra lui `main()`:

```python
def calculate_average(scores):
    total = 0
    for score in scores:
        total += score
    return total / len(scores)
```

La finalul lui `main()` (în afara buclei):

```python
    print("\nSummary:")
    print(f"You processed {len(scores)} students.")
    print(f"Class Average Score: {calculate_average(scores):.1f}")
```

Explică:

- `calculate_average`: `total = 0` **înainte** de buclă, `+=` în buclă (sumă într-o buclă). Mai târziu poți arăta că `sum(scores)` face același lucru.
- Funcția **returnează**, nu afișează: de aceea o putem testa.
- `len(scores)` nu poate fi `0`: cerem cel puțin un student.
- `:.1f` formatează cu o zecimală.

**Întreabă:** „De ce `total = 0` nu poate fi în buclă?”

Rulează exemplul din cerință: Alice 85, Bob 92, Carol 78 → `85.0`, cel mai mare `92 (Bob)`.

## Pasul 5 — Teste

Regula: un test, rulezi, vezi că trece. În `tests.py`, înlocuiește placeholder-ul:

```python
import unittest

from app import calculate_average, calculate_grade


class TestCalculateGrade(unittest.TestCase):
    def test_typical_scores(self):
        self.assertEqual(calculate_grade(95), "A")
        self.assertEqual(calculate_grade(85), "B")
        self.assertEqual(calculate_grade(30), "F")

    def test_boundaries(self):
        self.assertEqual(calculate_grade(90), "A")
        self.assertEqual(calculate_grade(89), "B")
        self.assertEqual(calculate_grade(59), "F")

    def test_invalid_scores_raise_value_error(self):
        with self.assertRaises(ValueError):
            calculate_grade(101)


class TestCalculateAverage(unittest.TestCase):
    def test_average(self):
        self.assertEqual(calculate_average([85, 92, 78]), 85)
        self.assertEqual(calculate_average([70]), 70)
```

Explică:

- `assertEqual(valoare_reală, valoare_așteptată)`; `assertRaises` verifică că funcția ridică eroarea.
- Frontierele (`90`/`89`, `59`) sunt locul unde apar greșelile `>` vs `>=`.
- Testăm **funcții pure**; `main()` și `read_int_in_range` cer input și nu se testează direct.

**Demonstrație (30 s):** schimbă `>= 90` în `> 90`; testul de frontieră pică. Readu codul.

**Întreabă:** „De ce nu putem scrie un test simplu pentru `main()`?” (cere tastatură și afișează.)
