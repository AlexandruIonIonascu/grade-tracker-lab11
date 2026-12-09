# Lab 11 — Tutoring Program Grade Tracker: aplicația completă, cap-coadă

Ghid pentru instructor. Construiești **live, împreună cu studenții**, o aplicație de consolă care reunește tot ce au lucrat la [Loops](https://github.com/AlexandruIonIonascu/Loops_lab_2026) și [Exceptions & Unit Tests](https://github.com/AlexandruIonIonascu/Exceptions_Lab_2026) și care are **aceeași structură** ca proiectul final ([Evaluative Conditioning](https://github.com/AlexandruIonIonascu/EvaluativeConditioning)): faze, helper de input reutilizabil, funcții pure, teste unitare.

Este un exercițiu de antrenament, **nu** o soluție pentru proiect: subiectul, datele și pragurile sunt altele.

## Ce conține repo-ul

| Fișier | Rol |
| --- | --- |
| `EXERCISE.md` | Cerința pentru studenți (în engleză, în stilul cerinței proiectului). O deschizi la începutul demonstrației. |
| `app.py` | Schelet gol, ca la proiect. **Aici scrii live.** |
| `tests.py` | Schelet gol de teste. **Aici scrii testele live**, imediat după fiecare funcție pură. |
| `solution/app.py`, `solution/tests.py` | Soluția completă de referință (14 teste). Nu o deschide pe proiector. |
| `README.md` | Acest ghid. |

Rulare: `python app.py` și `python tests.py` (sau `python -m unittest -v`). Pentru soluție: `cd solution`, apoi aceleași comenzi.

> Repo-ul este public, deci studenții pot citi `solution/` și acest ghid. Dacă nu vrei asta înainte de laborator, fă repo-ul privat până după sesiune sau mută `solution/` și `README.md` pe o ramură separată.

## Ce acoperă (temele de la Loops și Exceptions, unificate)

| Temă / concept | Unde apare în aplicație |
| --- | --- |
| Loops, tema 12: `while` + „another student? (yes/no)” | `collect_students`, `read_yes_no` |
| Loops: validare cu `while` | `read_int_in_range` |
| Loops: liste, `for`, `.append()`, sumă într-o buclă | `students`, `run_tutoring_program`, `display_results` |
| Loops: dicționare, scope | student = dicționar; constantele `TUTORING`, `SESSIONS` sunt citite în funcții fără `global` |
| Exceptions: `try/except/else` | `read_int_in_range` |
| Exceptions: `raise ValueError` | `calculate_grade` |
| Exceptions: `finally` | exercițiu de modificare live (drill 5) |
| Exceptions, Part 2 + opțional: `unittest`, valori de frontieră, `assertRaises` | `tests.py` |

## Legătura cu proiectul

| Exercițiu | Proiect |
| --- | --- |
| Grupuri tutoring / self-study | Condiții positive / negative (CS) |
| Scor inițial și final, `0–100` | Pre-test și post-test, `1–7` |
| Faza 1 → Faza 2 (4 sesiuni fixe, pauză cu Enter) → Faza 3 | Pre-test → 8 perechi CS–US cu pauză → post-test |
| **Aceeași** funcție `read_int_in_range` pentru scoruri și grup | Aceeași funcție pentru ratinguri `1–7` și (opțional) awareness `1–2` |
| `change = final - initial` | `change = post - pre` |
| `mean_change` per grup, `None` dacă grupul e gol | Media pe condiție |
| `effect = tutoring - self_study` | `ec_effect = pos - neg` |
| `interpret_effect` pură, praguri `5` și `10` | `interpret_effect` pură, praguri `0.5` și `2.0` |
| Teste pe funcții pure, frontiere și valori invalide | Cel puțin un test relevant (1 punct) |
| Modificare live, 5 minute (pasul 8) | Modificare live: 3 puncte la prezentare |

**Diferențe pe care trebuie să le spui clar:**

- Aici numărul de studenți este variabil (buclă `while` cu yes/no). În proiect sunt **4 nume fixe**, deci acolo parcurgi o listă fixă cu `for`, nu întrebi „încă unul?”.
- Aici scorurile sunt `0–100`, în proiect `1–7`. Pragurile din exercițiu (`5`/`10`) sunt inventate; proiectul are `0.5`/`2.0`.
- Dicționarele sunt **opționale** în proiect; aici le folosim fiindcă sunt cea mai curată reprezentare.
- Nu trage concluzii științifice din comparația tutoring / self-study.

## Plan orientativ: 90 de minute

| Minute | Activitate |
| --- | --- |
| 0–10 | Finalizează exercițiile de `unittest` rămase din laboratorul precedent. |
| 10–20 | Prezintă cerințele proiectului final și criteriile de notare (vezi „Legătura cu proiectul”). |
| 20–25 | **Pasul 0** — citim `EXERCISE.md`, calculăm exemplul pe hârtie. |
| 25–30 | **Pasul 1** — reprezentarea datelor. |
| 30–45 | **Pasul 2** — funcții pure + teste. |
| 45–53 | **Pasul 3** — validarea inputului. |
| 53–60 | **Pasul 4** — Faza 1 (`while`, listă de dicționare). |
| 60–67 | **Pasul 5** — Fazele 2 și 3 (`for`). |
| 67–75 | **Pasul 6** — raportul. |
| 75–80 | **Pasul 7** — `main` și rularea scenariilor. |
| 80–90 | **Pasul 8** — modificări live ca la examen + recapitulare. |

Dacă ești în urmă: sari peste `compute_effect` ca funcție separată (calculezi diferența în raport), scrie doar testele pentru `calculate_grade` și `interpret_effect`, iar pașii 6–7 îi parcurgi pe `solution/app.py`. Cel mai important este ca ei să vadă **ordinea** (date → funcții pure + teste → input → faze → raport → `main`) și pasul 8.

## Pregătire

- Deschide `EXERCISE.md` (previzualizare) și root `app.py` / `tests.py` într-un editor; ține un terminal deschis. `solution/` rămâne închis.
- Rulează o dată `python tests.py` pe schelet: trebuie să treacă `test_placeholder`.
- Metodă pe tot parcursul: **înainte să scrii cod, întreabă „ce ar trebui să facă?”; înainte să rulezi, întreabă „ce credeți că se va afișa?”**

---

## Pasul 0 — Citim cerința și calculăm pe hârtie (5 min)

Proiectează `EXERCISE.md`. Cere-le să calculeze exemplul pentru Alice (tutoring, 60 → 70) și Bob (self-study, 85 → 80):

- schimbări: `+10` și `-5`
- note finale: C și B; media finală: `75.00`
- medii pe grup: `+10.00` și `-5.00`
- efect: `10 - (-5) = +15` → `Strong`

**Întreabă:**

- „De ce diferența este 15 și nu 5?” (scădem un număr negativ → se adună; la fel ca în proiect, unde ambele grupuri pot crește din cauza familiarității și diferența le anulează).
- „Ce afișăm dacă nimeni nu e în self-study?” (nu 0: `0` ar fi o medie reală, aici nu avem date).
- „Care sunt fazele și care e legătura cu proiectul?” (le arăți tabelul de mai sus).

**Ce le spui:** orice aplicație de felul acesta se rezolvă în aceeași ordine: *date → calcule pure testate → input validat → faze → raport → `main`*. Nu scriem totul dintr-o dată.

---

## Pasul 1 — Datele (5 min)

În `app.py`, sub primul comentariu, scrie:

```python
TUTORING = "tutoring"
SELF_STUDY = "self-study"

SESSIONS = [
    {"topic": "Variables and data types", "activity": "Predict the output of 5 short snippets"},
    {"topic": "Conditionals", "activity": "Fix a broken if/elif chain"},
    {"topic": "Loops", "activity": "Trace a while loop on paper"},
    {"topic": "Exceptions", "activity": "Make input() crash, then handle it"},
]
```

Apoi, într-un cod separat (REPL sau o celulă temporară), arată **un student**:

```python
student = {"name": "Alice", "group": TUTORING, "before": 60, "after": 70}
print(student["before"])
```

**Ce explici:**

- Un dicționar grupează valorile unui student; `student["before"]` citește după cheie. O **listă de dicționare** (`students`) păstrează toți studenții. Lista `SESSIONS` este la fel.
- Constantele sunt scrise cu MAJUSCULE și stau în afara funcțiilor. Funcțiile le **citesc** fără `global` (legătură cu `10_scope.py`); `global` ar fi necesar doar dacă am *atribui* o valoare nouă.
- De ce constante pentru `"tutoring"`? O greșeală de scriere într-un string literal nu produce eroare, doar un rezultat greșit; o constantă greșită produce `NameError` imediat.

**Întreabă:** „Cum aș accesa activitatea din a doua sesiune?” (`SESSIONS[1]["activity"]`.)

---

## Pasul 2 — Funcții pure + teste, pe rând (15 min)

Regula: **o funcție, imediat un test, rulăm.** În `tests.py` ai nevoie de importuri; le extinzi pe parcurs:

```python
import unittest

from app import calculate_grade
```

### 2a — `calculate_grade` (`raise`) + testul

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

Înlocuiește `test_placeholder` cu:

```python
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
        self.assertEqual(calculate_grade(60), "D")
        self.assertEqual(calculate_grade(59), "F")
        self.assertEqual(calculate_grade(0), "F")

    def test_invalid_scores_raise_value_error(self):
        with self.assertRaises(ValueError):
            calculate_grade(-1)
        with self.assertRaises(ValueError):
            calculate_grade(101)
```

(În `solution/tests.py` sunt toate cele 10 frontiere; poți adăuga restul în pasul de recapitulare.)

**Ce explici:**

- **`return` / `print` / `raise`**: `return` dă o valoare apelantului, `print` doar afișează, `raise` semnalează o stare invalidă. Funcția nu cere input și nu afișează, deci o testăm direct, fără tastatură.
- Verificăm pragurile **descrescător**; fiecare `if` presupune că cele de dinainte nu s-au potrivit. De aceea `elif` nu este necesar după un `return`.
- Intervalul se verifică **primul**: altfel `-5` ar primi nota `F`.
- Frontierele (`90`/`89`, `60`/`59`, `0`, `100`) sunt locul unde apar erorile `>` vs `>=`.

**Întreabă:** „Ce întoarce `calculate_grade(89)`? Dar `calculate_grade(-1)`?” Rulează `python tests.py`.

**Demonstrație rapidă (30 s):** schimbă temporar `>= 90` în `> 90` și arată că testul de frontieră pică. Apoi readu codul.

### 2b — `calculate_change`

```python
def calculate_change(before, after):
    return after - before
```

```python
class TestChangeAndEffect(unittest.TestCase):
    def test_change(self):
        self.assertEqual(calculate_change(60, 70), 10)
        self.assertEqual(calculate_change(85, 80), -5)
        self.assertEqual(calculate_change(70, 70), 0)
```

Funcția este banală, dar este exact `post - pre` din proiect; ordinea argumentelor contează (`after - before`, nu invers). Testăm cele trei situații: pozitiv, negativ, zero.

### 2c — `mean_change` (parcurgere, filtrare, `None`)

```python
def mean_change(students, group):
    changes = []
    for student in students:
        if student["group"] == group:
            changes.append(calculate_change(student["before"], student["after"]))
    if not changes:
        return None
    return sum(changes) / len(changes)
```

Test (în aceeași clasă; adaugă `setUp` ca să nu repeți lista):

```python
    def setUp(self):
        self.students = [
            {"name": "Alice", "group": TUTORING, "before": 60, "after": 70},
            {"name": "Bob", "group": SELF_STUDY, "before": 80, "after": 75},
            {"name": "Carol", "group": TUTORING, "before": 50, "after": 70},
        ]

    def test_mean_change_per_group(self):
        self.assertEqual(mean_change(self.students, TUTORING), 15)
        self.assertEqual(mean_change(self.students, SELF_STUDY), -5)

    def test_mean_change_of_missing_group_is_none(self):
        self.assertIsNone(mean_change(self.students, "unknown"))
        self.assertIsNone(mean_change([], TUTORING))
```

Nu uita să imporți `TUTORING`, `SELF_STUDY`, `calculate_change`, `mean_change`.

**Ce explici:**

- Trei pași: colectăm schimbările grupului într-o listă, verificăm dacă e goală, abia apoi calculăm media.
- **Întreabă:** „De ce nu calculăm `sum(changes) / len(changes)` înainte de verificare?” (`ZeroDivisionError` — legătura cu Exceptions Ex. 1.) „De ce `None` și nu `0`?” (`0` ar însemna „nicio schimbare”, `None` înseamnă „nu avem date”.)
- `if not changes:` înseamnă „lista e goală”.

### 2d — `compute_effect` și `interpret_effect`

```python
def compute_effect(tutoring_mean, self_study_mean):
    if tutoring_mean is None or self_study_mean is None:
        return None
    return tutoring_mean - self_study_mean


def interpret_effect(effect):
    if effect >= 10:
        return "Strong"
    if effect >= 5:
        return "Moderate"
    return "Weak / None"
```

```python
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
```

**Ce explici:** `is None` (nu `== None`) este modul corect de a testa `None`. `interpret_effect` primește doar un **număr**; cazul „indisponibil” îl tratează apelantul (raportul), nu funcția de interpretare. Cere-le să-ți dicteze frontierele: `4.99`, `5`, `9.99`, `10`, o valoare negativă.

**Checkpoint:** `python -m unittest -v` — toate testele trec. Spune: „acum avem jumătate din logica aplicației și am verificat-o fără să tastăm nimic”.

---

## Pasul 3 — Validarea inputului (8 min)

Mai întâi arată **problema**: într-un fișier temporar, `score = int(input("Score: "))` și tastează `abc`. Citiți împreună traceback-ul: `ValueError`. Apoi scrie soluția:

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

**Cere-le să urmărească pe hârtie** apelul `read_int_in_range("Score: ", 0, 100)` cu intrările `abc`, `120`, `70`:

| Intrare | Ce se întâmplă | Rezultat |
| --- | --- | --- |
| `abc` | `int("abc")` ridică `ValueError` → `except` | mesaj, bucla reia |
| `120` | `int` reușește → `else`; `120` e în afara intervalului | mesaj, bucla reia |
| `70` | `int` reușește → `else`; `70` e în interval → `return` | funcția se încheie, întoarce `70` |

**Ce explici:**

- `try` conține doar linia care poate eșua. `except ValueError` prinde **doar** eroarea așteptată (un `except:` gol ar ascunde și bug-uri reale).
- `else` rulează **doar dacă `try` a reușit**; verificarea intervalului este logică de „succes”, nu de eroare, deci stă acolo. Fără `else` ar trebui să punem totul în `try`.
- `while True` + `return` este tiparul clasic: repetăm la nesfârșit, `return` este singura ieșire.
- **Două mesaje diferite**: nu e număr vs. număr în afara intervalului. Utilizatorul trebuie să afle ce a greșit.
- **Generalizarea**: `low` și `high` sunt parametri, deci aceeași funcție citește scoruri `0–100`, grupul `1–2` și, în proiect, ratinguri `1–7` și awareness `1–2`. „O singură funcție reutilizabilă” este exact ce cere proiectul.
- `read_yes_no` normalizează cu `.strip().lower()` (`" YES "` → `"yes"`) și întoarce un `bool`, ca apelantul să scrie direct `if not read_yes_no(...)`.

**Întreabă:** „Unde ar fi pus `int(input(...))` în afara lui `try` și ce s-ar fi întâmplat?” Testează manual: `abc`, `-1`, `101`, `100`, `0`.

> `finally` nu are un loc natural în acest helper; îl exersăm în pasul 8 (drill 5). Dacă vrei să-l arăți acum, el rulează la **fiecare** tură, inclusiv imediat înainte de `return`.

---

## Pasul 4 — Faza 1: colectarea studenților (7 min)

```python
def collect_students():
    print("--- Phase 1: Enrollment and initial scores ---")
    students = []
    while True:
        name = input("Student name: ").strip()
        group_number = read_int_in_range("Group (1 = tutoring, 2 = self-study): ", 1, 2)
        if group_number == 1:
            group = TUTORING
        else:
            group = SELF_STUDY
        before = read_int_in_range(f"Initial score for {name} (0-100): ", 0, 100)
        students.append({"name": name, "group": group, "before": before, "after": None})
        if not read_yes_no("Add another student? (yes/no): "):
            return students
```

**Ce explici:**

- `students = []` se creează **înainte** de buclă. Dacă ar fi în buclă, s-ar reinițializa la fiecare student (scope și durata de viață a variabilelor).
- La fiecare tură se adaugă **un dicționar** în listă cu `.append()`.
- `"after": None` este un loc rezervat: valoarea finală o aflăm abia în Faza 3. `None` înseamnă „încă nu are valoare”.
- Utilizatorul tastează `1` sau `2`, programul stochează `"tutoring"` sau `"self-study"`. Datele interne trebuie să fie clare; inputul poate fi scurt.
- Bucla se încheie cu `return students`, deci cel puțin un student există întotdeauna (de aceea mai târziu nu împărțim la zero la media finală).

**Checkpoint:** adaugă temporar în `main()` liniile `students = collect_students()` și `print(students)`, rulează cu doi studenți și arată lista de dicționare rezultată. **Întreabă:** „Ce conține `students[1]["group"]`?”

---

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

**Ce explici:**

- `range(len(SESSIONS))` dă indicii `0..3`; pentru afișare folosim `i + 1` (oamenii numără de la 1). Poți menționa `enumerate(SESSIONS, start=1)` ca alternativă, dar nu este necesar.
- Aceasta este aceeași structură ca faza de condiționare din proiect (8 perechi, „Trial 1/8”); spune-le explicit: „copiați ideea, nu textul”.
- `input(...)` fără variabilă: este doar o **pauză**, nu ne interesează ce se tastează.
- Ghilimelele din f-string: dacă f-string-ul folosește `"`, cheile dicționarului se scriu cu `'` (`session['topic']`).
- **Faza 3**: aceeași funcție `read_int_in_range`, doar prompt diferit. În buclă `student` este *același* dicționar din listă, nu o copie; atribuirea `student["after"] = ...` modifică lista.

**Întreabă:** „Ce s-ar întâmpla dacă am afișa raportul înainte de Faza 3?” (`after` e `None` → `TypeError` la scădere; de aceea ordinea fazelor contează.)

---

## Pasul 6 — Raportul (8 min)

```python
def display_results(students):
    print("\n=== Tutoring Program Results ===")
    total_final = 0
    for student in students:
        change = calculate_change(student["before"], student["after"])
        grade = calculate_grade(student["after"])
        total_final += student["after"]
        print(
            f"{student['name']} ({student['group']}): "
            f"Initial = {student['before']}, Final = {student['after']} | "
            f"Change = {change:+} | Grade = {grade}"
        )

    print(f"\nStudents: {len(students)}")
    print(f"Average final score: {total_final / len(students):.2f}")

    tutoring_mean = mean_change(students, TUTORING)
    self_study_mean = mean_change(students, SELF_STUDY)
    for group, mean in ((TUTORING, tutoring_mean), (SELF_STUDY, self_study_mean)):
        if mean is None:
            print(f"{group.capitalize()} mean change: unavailable (no students)")
        else:
            print(f"{group.capitalize()} mean change: {mean:+.2f}")

    effect = compute_effect(tutoring_mean, self_study_mean)
    if effect is None:
        print("Tutoring effect: unavailable (both groups are required)")
    else:
        print(f"Tutoring effect (tutoring - self-study): {effect:+.2f} -> {interpret_effect(effect)}")
```

Construiește-o în trei bucăți, rulând după fiecare (poți apela temporar `display_results` cu o listă scrisă de mână, fără input):

1. bucla pe studenți (afișare + `total_final`),
2. numărul de studenți și media finală,
3. mediile pe grup, efectul și interpretarea.

**Ce explici:**

- Raportul **nu calculează nimic singur**: apelează funcțiile pure deja testate. Aceasta este diferența dintre „cod testabil” și „cod care doar arată bine”.
- `total_final += ...` este tiparul sumă-în-buclă din `6_while_sum.py`. Nu avem nevoie de listă separată.
- `{change:+}` afișează semnul (`+10`, `-5`); `{mean:+.2f}` → semn și două zecimale; `{...:.2f}` → două zecimale.
- Tratarea lui `None` se face **în raport**: un rezultat indisponibil nu este un scor.
- `len(students)` nu poate fi `0` datorită Fazei 1; spune-o explicit, ca să nu pară un risc ignorat.
- Poți să nu intri în detaliul tuplului din `for group, mean in (...)`; spune doar că parcurgem două perechi (grup, medie) ca să nu repetăm blocul.

---

## Pasul 7 — `main()` și scenariile (5 min)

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

(Elimină liniile temporare de debug din pașii anteriori.)

**Ce explici:** `main()` doar **coordonează fazele**, nu conține logică. `if __name__ == "__main__":` face ca `python app.py` să pornească aplicația, dar `from app import ...` din `tests.py` să **nu** (altfel testele ar începe să ceară input).

**Rulează trei scenarii:**

| Scenariu | Ce arată |
| --- | --- |
| **A.** Alice (tutoring, 60 → 70), Bob (self-study, 85 → 80) | Exemplul din cerință: `+10.00`, `-5.00`, `+15.00 -> Strong`; medie finală `75.00` |
| **B.** Un singur student, în self-study | Media tutoring și efectul sunt `unavailable`, fără eroare |
| **C.** Intrări greșite: `abc`, `3` la grup, `120`, `maybe`, `-4` | Mesaje diferite, programul nu se oprește |

Rulează și `python tests.py` o ultimă dată.

---

## Pasul 8 — Modificări live, ca la examen (10 min)

La prezentarea proiectului, **3 din 9 puncte** sunt pentru o modificare cerută pe loc, în 5 minute, plus 3 puncte pentru întrebări despre propriul cod. Simulează asta acum: alege 2–3 voluntari, citește cerința, ei o implementează pe laptopul lor (sau pe proiector) și rulează testele. Structura corectă a aplicației face fiecare modificare mică.

Nu le da soluțiile înainte să încerce. Pentru fiecare drill, urmărește: **unde e schimbarea (funcția potrivită), a adăugat un test?**

### Drill 1 — Un nou nivel: `Very Strong` pentru efect `>= 15`

Se schimbă **doar** `interpret_effect`:

```python
def interpret_effect(effect):
    if effect >= 15:
        return "Very Strong"
    if effect >= 10:
        return "Strong"
    ...
```

Test nou: `self.assertEqual(interpret_effect(15), "Very Strong")`. **Capcana didactică:** testul existent `interpret_effect(25) == "Strong"` pică acum, pentru că regula s-a schimbat. Testele ne-au arătat ce comportament am modificat; actualizăm testul (valoarea `25` → `"Very Strong"`; păstrăm `10` pentru `Strong`).

### Drill 2 — Nu accepta nume goale

```python
def read_name():
    while True:
        name = input("Student name: ").strip()
        if name != "":
            return name
        print("The name cannot be empty.")
```

În `collect_students`, `name = read_name()`.

### Drill 3 — Afișează studentul cu cel mai mare scor final

Funcție pură, testabilă (pattern din „Loops”, `11_for_largest.py`):

```python
def find_best_student(students):
    best = students[0]
    for student in students:
        if student["after"] > best["after"]:
            best = student
    return best
```

În `display_results`: `best = find_best_student(students)` și `print(f"Top final score: {best['name']} ({best['after']})")`. Test: o listă cu 3 studenți → numele așteptat.

### Drill 4 — Câți studenți au progresat / au rămas la fel / au scăzut

```python
def count_trends(students):
    improved = 0
    same = 0
    worse = 0
    for student in students:
        change = calculate_change(student["before"], student["after"])
        if change > 0:
            improved += 1
        elif change < 0:
            worse += 1
        else:
            same += 1
    return improved, same, worse
```

Test: pentru `+10`, `-5`, `0` rezultatul este `(1, 1, 1)`. Afișarea o face `display_results`.

### Drill 5 — `finally`: afișează „Attempt processed.” după fiecare încercare de input

În `read_int_in_range` adaugă, la același nivel cu `try`/`except`/`else`:

```python
        finally:
            print("Attempt processed.")
```

**Întreabă:** „Se afișează mesajul și când se execută `return`?” Da — `finally` rulează întotdeauna, inclusiv imediat înainte de `return` (cum scrie în laboratorul Exceptions). Cu intrările `x`, `200`, `5` apare de trei ori.

### Alte idei (dacă mai ai timp)

- Schimbă pragurile la `8` și `15`: ce teste trebuie actualizate?
- Înlocuiește media finală cu media finală **per grup**.
- Adaugă a treia opțiune de grup (`3 = control`) — ce se schimbă în `read_int_in_range` și ce în rest? (primul răspuns: doar argumentul `2` → `3` și ramura `if/elif` din `collect_students`.)

---

## Întrebări de verificare, ca la examen (1 punct / întrebare)

La finalul sesiunii pune câteva întrebări unor studenți diferiți, ca să se obișnuiască cu formatul (răspuns în maximum un minut). Răspunsurile scurte:

1. **De ce `calculate_grade` folosește `raise` și nu `print`?** — Funcția pură nu afișează; semnalează o intrare imposibilă și lasă apelantul să decidă ce face; poate fi testată cu `assertRaises`.
2. **De ce `mean_change` întoarce `None` pentru un grup gol?** — `0` ar fi o medie reală; `None` spune „nu există date” și evită `ZeroDivisionError`.
3. **Ce se întâmplă dacă utilizatorul scrie `abc` la un scor?** — `int` ridică `ValueError`, `except` afișează mesajul, bucla `while True` reia întrebarea.
4. **Când rulează blocul `else` al unui `try`?** — Doar când nu s-a ridicat nicio excepție.
5. **De ce `read_int_in_range` are parametri `low` și `high`?** — Se reutilizează pentru scoruri și pentru grup (și în proiect pentru `1–7` și `1–2`).
6. **De ce `students = []` este înainte de buclă?** — Altfel s-ar goli la fiecare tură; datele trebuie să supraviețuiască iterațiilor.
7. **De ce `"after": None` la început?** — Valoarea finală nu există până în Faza 3; `None` marchează lipsa ei.
8. **Ce face `if __name__ == "__main__":`?** — Pornește aplicația doar la rularea directă; importul din teste nu o pornește.
9. **De ce poate `SESSIONS` să fie citit într-o funcție fără `global`?** — Funcția doar citește; `global` e necesar doar pentru a reatribui variabila.
10. **De ce `interpret_effect(5)` este `Moderate` și nu `Weak / None`?** — Prima condiție care se potrivește este `effect >= 5`, iar `5` o satisface (frontiera e inclusă).
11. **Care e diferența dintre `return`, `print` și `raise`?** — Valoare către apelant / text pe ecran / eroare.

---

## Transfer către proiect (3 min la final)

Cere-le să completeze cu voce tare:

| În exercițiu | În proiectul meu |
| --- | --- |
| `read_int_in_range(prompt, 0, 100)` | ... cu `1–7` pentru pre-test și post-test |
| `collect_final_scores` reutilizează funcția de citire | Post-testul reutilizează funcția de pre-test |
| `run_tutoring_program` (`for` pe `SESSIONS`, pauză) | Faza de condiționare cu cele 8 perechi |
| `mean_change`, `compute_effect`, `interpret_effect` | Medie pozitiv / negativ, `ec_effect`, interpretare cu pragurile **0.5 / 2.0** |
| `tests.py` cu frontiere și valori invalide | Teste pentru `interpret_effect` (`0.5`, `2.0`, valori sub și peste) |
| Drill-urile din pasul 8 | Modificarea live: **funcția potrivită, un test nou, rulare** |

Reamintește:

- În proiect avem **4 nume fixe**, deci **nu** există bucla „încă un student?”. Datele fixe se parcurg cu `for`.
- Dicționarele sunt opționale; listele paralele sunt acceptate.
- Scrie fiecare funcție **și testul ei** înainte de a trece mai departe; programul rulează fără erori sau avertismente și trebuie să fie pregătit pentru o modificare de 5 minute.
- Formularul de AI disclosure se încarcă în repo alături de `app.py` și `tests.py`.

## Greșeli frecvente (de urmărit la studenți)

- `int(input(...))` scris **în afara** lui `try`.
- `except:` fără tip de excepție, sau `except Exception`.
- `print` în loc de `return` într-o funcție pură; apoi funcția „arată bine” dar `assertEqual` pică (primește `None`).
- Funcții definite **după** `main()` / după apelul lor; sau cod rulat la import fără `if __name__ == "__main__":`.
- `students = []` în interiorul buclei `while`.
- `if mean == 0` în loc de `if mean is None`; împărțire înainte de verificarea listei goale.
- Frontiere cu `>` în loc de `>=`, sau teste doar pe valori „comode” (`95`, `85`) fără `90`, `89`.
- Calcule (`after - before`) duplicate în raport în loc să apeleze funcția pură.
- Ghilimele identice într-un f-string (`f"{student["name"]}"` — eroare în Python < 3.12).

## Verificare rapidă (pentru tine)

```bash
cd solution
python tests.py            # 14 teste, toate OK
python app.py              # rulează aplicația completă
```
