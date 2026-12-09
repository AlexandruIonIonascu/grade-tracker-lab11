# Lab 11 — Tutoring Program Grade Tracker: aplicația completă, cap-coadă

Ghid pentru instructor. Construiești **live, împreună cu studenții**, o aplicație de consolă care reunește Loops și Exceptions & Unit Tests și are **aceeași structură** ca proiectul final ([Evaluative Conditioning](https://github.com/AlexandruIonIonascu/EvaluativeConditioning)): faze, helper de input reutilizabil, funcții pure, teste unitare. Este un exercițiu de antrenament, nu o soluție pentru proiect.

## Fișiere

| Fișier | Rol |
| --- | --- |
| `EXERCISE.md` | Cerința pentru studenți (engleză, în stilul proiectului). |
| `app.py`, `tests.py` | Schelete goale, ca la proiect. **Aici scrii live.** |
| `solution/` | Soluția de referință (`app.py` + `tests.py`, 10 teste). Nu o proiecta. |
| `README.md` | Acest ghid. |

Rulare: `python app.py`, `python tests.py` (pentru soluție: `cd solution` întâi).

> Repo-ul e public: studenții pot citi `solution/` și ghidul. Fă-l privat până după lab dacă nu vrei asta.

## Ce acoperă și cum se leagă de proiect

| În exercițiu | Concept | În proiect |
| --- | --- | --- |
| Faza 1: `while` + „another student? (yes/no)” | `while`, listă de dicționare (tema 12) | — (în proiect cele 4 nume sunt fixe) |
| Faza 2: 4 sesiuni fixe + pauză Enter | `for` pe o listă fixă | 8 perechi CS–US + pauză |
| Faza 3: scoruri finale cu **aceeași** funcție | reutilizarea unei funcții | post-test cu funcția de pre-test |
| `read_int_in_range(prompt, low, high)` | `try/except/else`, `while True` | ratinguri `1–7` |
| `calculate_change`, `average_change` | funcții pure, sumă într-o buclă | `post - pre`, media pe condiție |
| `interpret_effect`, praguri `5` / `10` | `if` pe frontiere | `interpret_effect`, praguri `0.5` / `2.0` |
| `tests.py` | `unittest`, frontiere | cel puțin un test relevant |
| Pasul 8: modificări live | — | modificare live, 3 puncte |

**Ce e mai ușor decât proiectul (spune-le):** aici nu avem două condiții, deci nici diferența dintre două medii (`pos - neg`). În proiect o scriu ei singuri. Pragurile (`5`/`10`) sunt inventate; proiectul are `0.5`/`2.0`.

## Plan: ~60 de minute

| Minute | Pas |
| --- | --- |
| 0–5 | **0** — cerința și exemplul pe hârtie |
| 5–8 | **1** — datele |
| 8–20 | **2** — funcții pure + teste |
| 20–28 | **3** — validarea inputului |
| 28–35 | **4** — Faza 1 (`while`) |
| 35–42 | **5** — Fazele 2 și 3 (`for`) |
| 42–48 | **6** — raportul |
| 48–52 | **7** — `main` și scenariile |
| 52–60 | **8** — modificări live + 2–3 întrebări de verificare |

Dacă ești în urmă: pasul 6 îl parcurgi pe `solution/app.py` și scrii doar testele pentru `interpret_effect`.

Metodă pe tot parcursul: **înainte să scrii, întreabă „ce ar trebui să facă?”; înainte să rulezi, „ce credeți că afișează?”**

---

## Pasul 0 — Cerința pe hârtie (5 min)

Proiectează `EXERCISE.md`. Cere-le să calculeze exemplul: Alice `60 → 75`, Bob `70 → 75`.

- schimbări `+15` și `+5` → medie `(15 + 5) / 2 = 10` → `Strong`

**Întreabă:** „De ce `Strong` și nu `Moderate`?” (`10 >= 10`: frontiera e inclusă.) „Care sunt fazele?” (Fazele 1–2–3 din proiect, în aceeași ordine.)

**Spune:** orice aplicație de felul acesta se construiește în aceeași ordine: *date → funcții pure testate → input validat → faze → raport → `main`*.

## Pasul 1 — Datele (3 min)

```python
SESSIONS = [
    {"topic": "Variables and data types", "activity": "Predict the output of 5 short snippets"},
    {"topic": "Conditionals", "activity": "Fix a broken if/elif chain"},
    {"topic": "Loops", "activity": "Trace a while loop on paper"},
    {"topic": "Exceptions", "activity": "Make input() crash, then handle it"},
]
```

Arată un student: `student = {"name": "Alice", "before": 60, "after": 75}` și `student["before"]`.

- Un dicționar grupează valorile unui student; `students` va fi o **listă de dicționare**.
- `SESSIONS` e o constantă (MAJUSCULE), în afara funcțiilor; funcțiile o **citesc** fără `global`.

**Întreabă:** „Cum accesez activitatea din a doua sesiune?” (`SESSIONS[1]["activity"]`)

## Pasul 2 — Funcții pure + teste, pe rând (12 min)

Regula: **o funcție, imediat un test, rulăm.** În `tests.py` înlocuiești placeholder-ul; importurile le extinzi pe parcurs (`from app import calculate_change`, apoi `average_change`, `interpret_effect`).

### 2a — `calculate_change`

```python
def calculate_change(before, after):
    return after - before
```

```python
class TestCalculateChange(unittest.TestCase):
    def test_positive_negative_and_zero_change(self):
        self.assertEqual(calculate_change(60, 75), 15)
        self.assertEqual(calculate_change(85, 80), -5)
        self.assertEqual(calculate_change(70, 70), 0)
```

Explică: funcția **returnează**, nu afișează și nu cere input, deci o testăm direct. Ordinea contează (`after - before`). Rulează `python tests.py`.

### 2b — `average_change`

```python
def average_change(students):
    total = 0
    for student in students:
        total += calculate_change(student["before"], student["after"])
    return total / len(students)
```

```python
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
```

Explică: `total = 0` înainte de buclă, `+=` la fiecare tură (sumă într-o buclă). Refolosim `calculate_change`, nu rescriem `after - before`. **Întreabă:** „Ce se întâmplă pentru o listă goală?” (`ZeroDivisionError`; nu poate apărea, pentru că Faza 1 cere cel puțin un student.)

### 2c — `interpret_effect`

```python
def interpret_effect(average):
    if average >= 10:
        return "Strong"
    if average >= 5:
        return "Moderate"
    return "Weak / None"
```

```python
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
```

Explică: verificăm pragurile **descrescător**; primul `if` care se potrivește returnează. Cere-le să dicteze frontierele (`4.99`, `5`, `9.99`, `10`, o valoare negativă).

**Demonstrație (30 s):** schimbă `>= 10` în `> 10`; testul `interpret_effect(10)` pică. Readu codul.

**Checkpoint:** `python tests.py` — toate trec. „Avem toată logica de calcul și am verificat-o fără să tastăm nimic.”

## Pasul 3 — Validarea inputului (8 min)

Arată **problema** întâi: `int(input("Score: "))` și tastezi `abc` → `ValueError`. Apoi:

```python
def read_int_in_range(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("That is not a whole number. Try again.")
        else:
            if low <= value <= high:
                return value
            print(f"The number must be between {low} and {high}. Try again.")


def read_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "no"):
            return answer == "yes"
        print("Please type yes or no.")
```

**Cere-le să urmărească** `read_int_in_range("Score: ", 0, 100)` cu intrările `abc`, `120`, `70`:

| Intrare | Ce se întâmplă |
| --- | --- |
| `abc` | `int` ridică `ValueError` → `except` → mesaj, bucla reia |
| `120` | `int` reușește → `else`; în afara intervalului → mesaj, bucla reia |
| `70` | `int` reușește → `else`; în interval → `return 70` |

Explică:

- `try` conține doar linia care poate eșua; `except ValueError` prinde doar eroarea așteptată.
- `else` rulează **doar dacă `try` a reușit**; verificarea intervalului e logică de succes.
- `while True` + `return` e singura ieșire din buclă.
- `low` și `high` sunt parametri: aceeași funcție va citi `1–7` în proiect.
- `read_yes_no` normalizează cu `.strip().lower()` și întoarce `True`/`False`.

Testează manual: `abc`, `-1`, `101`, `100`, `0`.

## Pasul 4 — Faza 1: colectarea studenților (7 min)

```python
def collect_students():
    print("--- Phase 1: Enrollment and initial scores ---")
    students = []
    while True:
        name = input("Student name: ").strip()
        before = read_int_in_range(f"Initial score for {name} (0-100): ", 0, 100)
        students.append({"name": name, "before": before, "after": None})
        if not read_yes_no("Add another student? (yes/no): "):
            return students
```

- `students = []` e **înainte** de buclă; în buclă s-ar goli la fiecare tură.
- La fiecare tură adăugăm **un dicționar** cu `.append()`.
- `"after": None` rezervă locul pentru valoarea din Faza 3.
- Bucla se încheie cu `return`, deci avem cel puțin un student.

**Checkpoint:** în `main()` pune temporar `print(collect_students())`, rulează cu doi studenți. **Întreabă:** „Ce conține `students[1]["before"]`?”

## Pasul 5 — Fazele 2 și 3 (7 min)

```python
def run_tutoring_program():
    print("\n--- Phase 2: Tutoring program ---")
    for i in range(len(SESSIONS)):
        session = SESSIONS[i]
        print(f"Session {i + 1}/{len(SESSIONS)}: {session['topic']} --- {session['activity']}")
        input("Press Enter when the session is finished...")
        print()


def collect_final_scores(students):
    print("--- Phase 3: Final scores ---")
    for student in students:
        student["after"] = read_int_in_range(f"Final score for {student['name']} (0-100): ", 0, 100)
```

- `range(len(SESSIONS))` dă `0..3`; afișăm `i + 1` (oamenii numără de la 1).
- `input(...)` fără variabilă e doar o **pauză**.
- Aceasta e structura fazei de condiționare din proiect („Trial 1/8”): copiază ideea, nu textul.
- Faza 3 reutilizează `read_int_in_range`; `student` e **același** dicționar din listă, deci atribuirea modifică lista.

**Întreabă:** „Ce se întâmplă dacă afișăm raportul înainte de Faza 3?” (`after` e `None` → `TypeError`; ordinea fazelor contează.)

## Pasul 6 — Raportul (6 min)

```python
def display_results(students):
    print("\n=== Tutoring Program Results ===")
    for student in students:
        change = calculate_change(student["before"], student["after"])
        print(
            f"{student['name']}: Initial = {student['before']}, "
            f"Final = {student['after']} | Change = {change:+}"
        )

    average = average_change(students)
    print(f"\nStudents: {len(students)}")
    print(f"Average change: {average:+.2f} -> {interpret_effect(average)}")
```

- Raportul **nu calculează nimic singur**: apelează funcțiile pure deja testate.
- `{change:+}` afișează semnul; `{average:+.2f}` semn și două zecimale.
- Dacă ai f-string cu `"`, cheile dicționarului se scriu cu `'` (`student['name']`).

## Pasul 7 — `main()` și scenariile (4 min)

```python
def main():
    print("Starting Tutoring Program Grade Tracker...")
    students = collect_students()
    run_tutoring_program()
    collect_final_scores(students)
    display_results(students)


if __name__ == "__main__":
    main()
```

Șterge liniile temporare de debug. `main()` doar **coordonează fazele**. `if __name__ == "__main__":` face ca `python app.py` să pornească aplicația, iar `from app import ...` din teste să **nu** o pornească.

Rulează:

| Scenariu | Rezultat |
| --- | --- |
| **A.** Alice `60 → 75`, Bob `70 → 75` | `+10.00 -> Strong` |
| **B.** Un student, `60 → 63`, apoi intrări greșite (`abc`, `120`, `maybe`) | `+3.00 -> Weak / None`, mesaje de eroare, fără crash |

---

## Pasul 8 — Modificări live, ca la examen (8 min)

La proiect, **3 din 9 puncte** sunt pentru o modificare cerută pe loc, în 5 minute. Alege 1–2 voluntari, dă-le cerința, lasă-i să implementeze și să ruleze testele. Urmărește: **au modificat funcția potrivită? au adăugat un test?** Nu le da soluția înainte să încerce.

**Drill 1 — nivel nou: `Very Strong` pentru `>= 15`.** Se schimbă doar `interpret_effect`: un `if average >= 15: return "Very Strong"` înaintea celorlalte. Test nou: `interpret_effect(15) == "Very Strong"`. **Capcană didactică:** testul existent `interpret_effect(25) == "Strong"` pică acum; testele ne arată ce comportament am schimbat.

**Drill 2 — nu accepta nume goale.**

```python
def read_name():
    while True:
        name = input("Student name: ").strip()
        if name != "":
            return name
        print("The name cannot be empty.")
```

În `collect_students`: `name = read_name()`.

**Drill 3 — afișează studentul cu cel mai mare scor final.**

```python
def find_best_student(students):
    best = students[0]
    for student in students:
        if student["after"] > best["after"]:
            best = student
    return best
```

În raport: `best = find_best_student(students)` și `print(f"Top final score: {best['name']} ({best['after']})")`. Test: trei studenți → numele așteptat.

**Drill 4 — `finally`: „Attempt processed.” după fiecare încercare.** În `read_int_in_range`, la același nivel cu `try`/`except`/`else`:

```python
        finally:
            print("Attempt processed.")
```

**Întreabă:** „Apare și când se execută `return`?” Da, `finally` rulează mereu. Cu `x`, `200`, `5` apare de trei ori.

**Drill 5 (mai lung, bonus) — nota finală cu `raise`.**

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
```

În raport: `grade = calculate_grade(student["after"])` și `| Grade = {grade}` în linia studentului. Teste: `95 → "A"`, `90 → "A"`, `89 → "B"`, `59 → "F"` și `with self.assertRaises(ValueError): calculate_grade(101)`.

### Întrebări de verificare (1 punct / întrebare la proiect)

Pune 2–3 întrebări unor studenți diferiți (răspuns în maximum un minut):

1. **Ce se întâmplă dacă utilizatorul scrie `abc` la un scor?** — `int` ridică `ValueError`, `except` afișează mesajul, `while True` reia întrebarea.
2. **Când rulează blocul `else` al unui `try`?** — Doar când nu s-a ridicat nicio excepție.
3. **De ce `read_int_in_range` are parametri `low` și `high`?** — Se reutilizează pentru orice interval (în proiect `1–7`).
4. **De ce `students = []` e înainte de buclă?** — Altfel s-ar goli la fiecare tură.
5. **De ce `"after": None` la început?** — Valoarea finală nu există până în Faza 3.
6. **Ce face `if __name__ == "__main__":`?** — Pornește aplicația doar la rulare directă, nu la import din teste.
7. **De ce `interpret_effect(5)` e `Moderate`?** — `5 >= 5`; frontiera e inclusă.
8. **Diferența dintre `return`, `print` și `raise`?** — Valoare către apelant / text pe ecran / eroare.

## Transfer spre proiect (2 min)

- Același tipar: `read_int_in_range(prompt, 1, 7)` pentru pre-test și post-test (aceeași funcție).
- Faza de condiționare = `for` pe cele 8 perechi, cu pauză Enter.
- În proiect sunt **două condiții**: media schimbării se calculează separat pe pozitiv și negativ, iar efectul este `pos - neg`; abia acesta se interpretează, cu pragurile `0.5` și `2.0`.
- Scrie fiecare funcție **și testul ei** înainte să treci mai departe, ca în acest lab.
- Dicționarele sunt opționale; listele paralele sunt acceptate.

## Greșeli frecvente

- `int(input(...))` în afara lui `try`; `except:` fără tip.
- `print` în loc de `return` într-o funcție pură (testul primește `None`).
- Funcții definite după apelul lor; cod rulat la import fără `if __name__ == "__main__":`.
- `students = []` în interiorul buclei; `total = 0` în interiorul buclei.
- Frontiere cu `>` în loc de `>=`; teste doar pe valori „comode”, fără `10`, `5`, `4.99`.
- Calcule duplicate în raport în loc să apeleze funcția pură.
