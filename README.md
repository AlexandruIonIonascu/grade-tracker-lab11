# Lab 11 — Grade Tracker: ghid pentru instructor

Construiești live, cu studenții, **de la zero**, pornind de la cerință: `calculate_grade`, `display_report`, apoi `for`, validare cu excepții, liste, teste. Aceeași structură ca proiectul final ([Evaluative Conditioning](https://github.com/AlexandruIonIonascu/EvaluativeConditioning)), la scară mică. Durată: **~50 de minute**.

| Fișier | Rol |
| --- | --- |
| `EXERCISE.md` | Cerința pentru studenți (engleză). |
| `app.py` | Schelet gol (doar `main()`), ca la proiect. **Aici scrii live.** |
| `tests.py` | Schelet gol, pentru testele scrise live. |
| `solution/` | Soluția completă (4 teste). Nu o proiecta. |

Rulare: `python app.py`, `python tests.py` (pentru soluție: `cd solution`).

> Repo-ul e public, deci studenții pot citi `solution/` și ghidul. Fă-l privat până după lab dacă nu vrei asta.

## Legătura cu proiectul

| Aici | În proiect |
| --- | --- |
| `read_int_in_range(prompt, low, high)`, folosit pentru scoruri și pentru numărul de studenți | aceeași funcție pentru ratinguri `1–7`, folosită la pre-test și post-test |
| `for` + `.append()` într-o listă (`scores`) | `for` pe cele 4 nume; liste pentru scoruri |
| `calculate_average(scores)` | media schimbărilor pe condiție |
| `calculate_grade` cu praguri | `interpret_effect` cu praguri (`0.5`, `2.0`) |
| `tests.py`: frontiere + `assertRaises` | cel puțin un test relevant |
| Pasul 6: modificări live | modificare live, 3 puncte |

Spune explicit: în proiect nu întrebi „câți studenți?”, pentru că cele 4 nume sunt fixe; și acolo ei scriu singuri diferența `pos - neg` și interpretarea ei.

## Plan

| Minute | Pas |
| --- | --- |
| 0–10 | **1** — cerința și funcțiile de bază |
| 10–22 | **2** — validarea cu `try/except` |
| 22–32 | **3** — `for` și liste |
| 32–39 | **4** — sumar: media |
| 39–47 | **5** — teste |
| 47–52 | **6** — modificări live |

Metodă: înainte să scrii, întreabă „ce ar trebui să facă?”; înainte să rulezi, „ce credeți că afișează?”. Dacă ești în urmă, scrie testele doar pentru `calculate_grade` și `calculate_average`, iar pasul 6 îl faci pe scurt.

---

## Pasul 1 — Cerința și funcțiile de bază (10 min)

Proiectează `EXERCISE.md` și citiți-o împreună. Pe tablă, lista de construit: **(0)** notă + raport, **(1)** câți studenți, **(2)** scor invalid fără crash, **(3)** liste, **(4)** sumar, **(5)** teste. `app.py` e gol: scrii totul în fața lor.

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

## Pasul 2 — Validarea (12 min)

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
- `low` și `high` sunt parametri, deci o folosim și pentru numărul de studenți (`1–100`); aceeași funcție va citi `1–7` în proiect.

Verifică temporar în `main()`: `print(read_int_in_range("Score: ", 0, 100))` și tastează `abc`, `110`, `-1`, `100`, `0`. Apoi șterge linia; o folosim în pasul următor.

## Pasul 3 — `for` și liste (10 min)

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
- `scores = []` e creată **înainte** de buclă; în buclă s-ar goli la fiecare tură.
- `.append()` adaugă la sfârșit; `scores[0]` e scorul primului student.
- Aceeași funcție de citire, două utilizări.

**Checkpoint:** rulează cu 2 studenți; la final pune temporar `print(scores)`. **Întreabă:** „Ce conține `scores[1]`?”

## Pasul 4 — Sumarul (7 min)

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

## Pasul 5 — Teste (8 min)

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

## Pasul 6 — Modificări live, ca la examen (5 min)

La proiect, **3 din 9 puncte** sunt pentru o modificare cerută pe loc, în 5 minute. Alege 1–2 voluntari. Urmărește: au modificat funcția potrivită? au adăugat un test?

- **Drill 1 — „Pass/Fail”: un student trece dacă are `>= 50`.** Funcție nouă `is_passing(score)` + test pe `49` și `50`; raportul afișează `Passed` / `Failed`.
- **Drill 2 — nume goale.** Funcție `read_name()`: `while True`, `name = input(...).strip()`, dacă `name != ""` → `return name`, altfel mesaj.
- **Drill 3 — afișează câți studenți au scor peste medie.** Funcție `count_above_average(scores)` cu `for` + test.
- **Drill 4 — `finally`:** în `read_int_in_range`, adaugă `finally: print("Attempt processed.")` la nivelul lui `try`. Se afișează la fiecare încercare, inclusiv înainte de `return`.

## Întrebări de verificare (1 punct la proiect)

1. **Ce se întâmplă dacă utilizatorul scrie `abc` la scor?** — `int` ridică `ValueError`, `except` afișează mesajul, bucla reia întrebarea.
2. **Când rulează `else` după `try`?** — Doar dacă nu s-a ridicat nicio excepție.
3. **De ce `read_int_in_range` are `low` și `high`?** — Se reutilizează pentru orice interval.
4. **De ce `scores = []` e înainte de buclă?** — Altfel s-ar goli la fiecare tură.
5. **De ce `calculate_average` nu are `print`?** — E funcție pură: returnează, deci se poate testa.
6. **De ce `total = 0` e înaintea buclei?** — Altfel suma s-ar reseta la fiecare tură.

## Transfer spre proiect (2 min)

- Pre-test: un `for` pe cele 4 nume, cu `read_int_in_range(prompt, 1, 7)`. Post-test: **aceeași funcție**.
- Datele pot sta în liste (ca aici) sau în dicționare.
- Scrie fiecare funcție **și testul ei** înainte să treci la următoarea.
- Calculele (schimbare, medii, `pos - neg`, interpretare) sunt funcții pure testate.

## Greșeli frecvente

- `int(input(...))` în afara lui `try`; `except:` fără tip.
- `print` în loc de `return` într-o funcție pură (testul primește `None`).
- `scores = []` sau `total = 0` în interiorul buclei.
- Frontiere cu `>` în loc de `>=`; teste doar pe valori „comode”.
- Funcții definite după `main()` sau apelate înainte să fie definite.
