# Ghid — Grade Tracker (for, liste, excepții)

Cerința: `EXERCISE.md`. Se scrie în `app.py` (gol), testele în `tests.py`.
Soluția completă: `app_solved.py` și `tests_solved.py`.

## Pasul 1 — `calculate_grade` și `display_grade_report`

```python
def calculate_grade(score):
    if score < 60:
        return "F"
    elif score < 70:
        return "D"
    elif score < 80:
        return "C"
    elif score < 90:
        return "B"
    else:
        return "A"


def display_grade_report(name, score, grade):
    print("\nGrade Report:")
    print(f"Name: {name}")
    print(f"Score: {score}")
    print(f"Grade: {grade}")
```

**De explicat**
- `calculate_grade` doar **returnează** (nu afișează) → se poate testa. `display_grade_report` doar **afișează**.
- Verificăm de jos în sus: `elif` se execută doar dacă condiția de dinainte a fost falsă, deci `< 70` înseamnă de fapt `60–69`.

## Pasul 2 — Numele și scorul (excepții)

```python
def get_student_name():
    return input("\nEnter student's name: ")


def get_student_score(student_name):
    while True:
        try:
            student_score = int(input(f"Enter {student_name}'s score: "))
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            continue
        if student_score >= 0 and student_score <= 100:
            return student_score
        print("Invalid score! Please enter a number between 0 and 100.")
```

**De explicat**
- `int("eighty-five")` aruncă `ValueError`. Programul s-ar opri, așa că punem `int(...)` într-un `try` și prindem eroarea cu `except ValueError`.
- Prindem doar `ValueError`, nu orice excepție (altfel ascundem și bug-uri reale).
- `while True` repetă până când ajungem la `return`. `continue` sare la următoarea încercare.
- Sunt două feluri de input greșit: nu e număr (excepție) și număr în afara 0–100 (verificare cu `if`).

## Pasul 3 — Numărul de studenți

```python
def get_number_of_students():
    while True:
        try:
            number_of_students = int(input("How many students do you want to enter? "))
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            continue
        if number_of_students > 0:
            return number_of_students
        print("Invalid number! Please enter at least 1 student.")
```

**De explicat**
- Același tipar ca la scor. Cerem cel puțin 1 student, altfel media ar împărți la 0.

## Pasul 4 — Datele unui student

```python
def get_student_data():
    name = get_student_name()
    score = get_student_score(name)
    return name, score
```

**De explicat**
- O funcție poate returna mai multe valori (de fapt un tuplu), iar la apel le despachetăm: `name, score = get_student_data()`.

## Pasul 5 — Bucla `for` și lista

```python
def process_students():
    number_of_students = get_number_of_students()
    scores = []
    for _ in range(number_of_students):
        student_name, student_score = get_student_data()
        student_grade = calculate_grade(student_score)
        display_grade_report(student_name, student_score, student_grade)
        scores.append(student_score)
    return scores
```

**De explicat — liste**
- O listă păstrează mai multe valori într-o singură variabilă: `[85, 92, 78]`.
- `scores = []` creează o listă goală. O creăm **înainte** de buclă; dacă am crea-o în buclă, s-ar goli la fiecare student.
- `.append(x)` adaugă `x` la sfârșit. Elementele se numără de la 0: `scores[0]` e primul.
- `len(scores)` este numărul de elemente. Nu mai trebuie să ținem un contor separat: numărul de studenți procesați e `len(scores)`.
- `for _ in range(n)` repetă de `n` ori. `_` înseamnă că nu ne trebuie valoarea contorului.

## Pasul 6 — Media și `main`

```python
def calculate_average(scores):
    total = 0
    for score in scores:
        total += score
    return total / len(scores)
```

```python
def main():
    scores = process_students()
    print("\nSummary:")
    print(f"You processed {len(scores)} students.")
    print(f"Class Average Score: {calculate_average(scores):.1f}")


if __name__ == "__main__":
    main()
```

**De explicat**
- `for score in scores` parcurge direct elementele listei. Este varianta pentru liste, spre deosebire de `range(...)` când vrem doar să repetăm.
- `total` pornește de la 0 și acumulează. (Există și `sum(scores)`, dar întâi o scriem de mână.)
- `/` dă mereu `float`, de aceea afișăm `85.0`. `:.1f` formatează cu o zecimală.
- `if __name__ == "__main__":` rulează `main()` doar când pornim fișierul direct, nu când este importat (necesar pentru teste).

## Pasul 7 — Teste

În `tests.py` se testează doar funcțiile pure: `calculate_grade` (valori tipice și limitele 59/60, 69/70, 79/80, 89/90) și `calculate_average` (`[85, 92, 78]` → `85`, `[85, 95]` → `90`).

```python
import unittest

from app import calculate_average, calculate_grade
```

Rulare: `python tests.py`

**De explicat**
- Funcțiile cu `input`/`print` nu se testează ușor; de aceea logica (nota, media) este separată în funcții pure.
- Testăm limitele, pentru că acolo apar greșelile (`<` vs `<=`).
