# Lab 11 — Grade Tracker: de la temă la proiect

Un walkthrough al temei 12 din [Loops Lab](https://github.com/AlexandruIonIonascu/Loops_lab_2026), extins cu scoruri inițiale/finale, grupuri, validarea inputului și teste. Este **un exercițiu de antrenament**, nu o soluție pentru [proiectul de Evaluative Conditioning](https://github.com/AlexandruIonIonascu/EvaluativeConditioning).

## Fișiere

- `cerinta.py` — cerința completă și un exemplu de calcul.
- `grade_tracker.py` — soluția completă pentru referință; rulează cu `python grade_tracker.py`.
- `test_grade_tracker.py` — scheletul testelor de completat live. La început, toate testele sunt **omise**; înlocuiește fiecare `skipTest` cu aserțiuni.
- `README.md` — ghidul prezentării; include și soluții, deci nu îl proiecta integral de la început.

Repo-ul este public, deci studenții pot vedea soluția. Pentru demonstrație, pornește într-o copie sau într-un fișier gol și construiește soluția treptat. Dacă folosești alt nume pentru fișierul live, modifică importul din `test_grade_tracker.py` în consecință.

## Legătura cu proiectul

| Exercițiu | Proiect |
| --- | --- |
| Studenți și grupuri A/B | Nume CS și condiții pozitivă/negativă |
| Scor inițial și final 0–100 | Pre-test și post-test 1–7 |
| Schimbare `final - inițial` | Schimbare `post - pre` |
| Media schimbărilor în A și B; diferența A − B | Media schimbărilor pe condiții; efectul EC pozitiv − negativ |
| Interpretarea diferenței și unit tests | Funcție pură pentru interpretarea efectului și unit tests |
| `while`, `try/except`, listă de dicționare | Aceleași instrumente pot fi folosite pentru validare și organizarea datelor |

Diferențe importante: aici introducem un număr variabil de studenți, câte unul cu ambele scoruri; proiectul cere **patru nume fixe**, pre-test pentru toate, opt perechi fixe CS–US cu pauze, apoi post-test pentru toate. În proiect dicționarele sunt recomandate, dar **opționale**. Pragurile de interpretare din acest exercițiu (5 și 10) sunt inventate pentru demonstrație; proiectul are alte praguri (0.5 și 2.0). Nu trage concluzii științifice din comparația A/B.

## Plan orientativ: 90 de minute

| Minute | Activitate |
| --- | --- |
| 0–15 | Termină exercițiile de `unittest`. |
| 15–22 | Discută cerințele proiectului și asemănările cu exercițiul. |
| 22–30 | Citește cerința; cere studenților să calculeze exemplul pe hârtie. |
| 30–68 | Construiește treptat reprezentarea datelor, validarea, calculele și raportul. |
| 68–83 | Completează testele pentru funcțiile pure. |
| 83–90 | Rulează un scenariu complet și discută transferul spre proiect. |

Este un plan ambițios: dacă timpul se scurtează, construiește mai întâi un student, `calculate_change`, `read_score` și un test, apoi folosește soluția pentru a explica pe scurt restul. Media pe grup și diferența rămân cerințe ale exercițiului, dar pot fi continuate ulterior.

## Pregătire

Deschide cerința și un fișier gol pentru lucru live. Ține soluția de referință la îndemână și deschide scheletul testelor doar la pasul de testare. Întreabă înainte de fiecare secțiune ce cod ar trebui scris, apoi cere-le să anticipeze rezultatul înainte să îl rulezi.

### Pasul 1 — Înțelegem datele (pauză de gândire)

Cere-le să calculeze pentru Alice (A, 60 → 70) și Bob (B, 80 → 75): schimbările sunt `+10` și `-5`, media scorurilor finale `72.50`, mediile de schimbare `+10.00` și `-5.00`, iar diferența A − B este `+15.00`.

**Întreabă:** „De ce diferența este 15, nu 5?” și „Ce ar trebui afișat dacă nu există niciun student în B?” Explică faptul că un rezultat indisponibil nu este același lucru cu media zero.

Arată o posibilă reprezentare:

```python
students = [
    {"name": "Alice", "group": "A", "before": 60, "after": 70},
    {"name": "Bob", "group": "B", "before": 80, "after": 75},
]
```

**Oprește-te:** explică lista, dicționarul, cheile și accesul `students[0]["before"]`. O listă de dicționare grupează valorile asociate fiecărui student; nu este singura reprezentare posibilă în proiect.

### Pasul 2 — Funcții pure: note și schimbare

Scrie `calculate_grade(score)` din `grade_tracker.py`: verifică intervalul cu `raise ValueError`, apoi verifică pragurile descrescător și returnează nota. Scrie și:

```python
def calculate_change(before, after):
    return after - before
```

**Întreabă:** „Ce se întoarce pentru 90, 89 și -1? Dar pentru `calculate_change(80, 75)`?” Explică diferența dintre `return`, `print` și `raise`. Funcțiile nu cer input și nu afișează, așa că pot fi testate direct.

### Pasul 3 — Validarea și reutilizarea inputului

Scrie funcția de citire a unui scor:

```python
def read_score(prompt):
    while True:
        try:
            score = int(input(prompt))
            if score < 0 or score > 100:
                raise ValueError("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a whole-number score between 0 and 100.")
        else:
            return score
```

**Oprește-te:** urmărește ce se întâmplă cu `abc`, `120`, apoi `70`. `int` poate ridica `ValueError`; verificarea intervalului ridică aceeași excepție pentru un număr invalid; `except` informează și reia bucla; `else` returnează doar scorul valid. Aceeași funcție primește prompturi diferite pentru scorul inițial și final.

Adaugă `read_group()` și `read_continue()` din soluția de referință. Arată normalizarea cu `strip()`, `upper()` sau `lower()` și bucla care reîntreabă la valori invalide. În proiect, aceeași idee se aplică intervalului 1–7; pauza de Enter dintre perechi nu are nevoie de conversie numerică.

### Pasul 4 — Colectarea în buclă

Construiți împreună `collect_students()`:

```python
def collect_students():
    students = []
    while True:
        name = input("Student name: ")
        group = read_group()
        before = read_score("Initial score (0-100): ")
        after = read_score("Final score (0-100): ")
        students.append({"name": name, "group": group, "before": before, "after": after})
        if not read_continue():
            return students
```

**Oprește-te după primul student:** întreabă ce conține lista și de ce este creată înainte de buclă. Arată că se adaugă un dicționar la fiecare tură. Cel puțin un student este colectat înainte de oprire; în soluție asta permite calculul mediei finale fără împărțire la zero.

### Pasul 5 — Medii pe grupuri și interpretare

Scrie `mean_change(students, group)` împreună cu studenții: parcurge lista, adaugă schimbările studenților din grup într-o listă, iar dacă lista este goală întoarce `None`; altfel întoarce `sum(changes) / len(changes)`.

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

**Întreabă:** „De ce nu calculăm media înainte să verificăm dacă lista este goală?” Apoi scrie `interpret_difference(difference)` folosind pragurile din cerință: `>= 10` Strong, `>= 5` Moderate, altfel Weak / None. **Oprește-te la limite:** cere rezultate pentru `4.99`, `5`, `9.99`, `10` și o diferență negativă.

### Pasul 6 — Raport și legarea programului

Construiește `display_results(students)` folosind funcțiile deja scrise. Parcurge fiecare student și afișează valorile inițială/finală, schimbarea și nota finală; apoi numărul de studenți, media scorurilor finale și mediile pe grup. Dacă una dintre mediile de grup este `None`, afișează că diferența nu este disponibilă; altfel calculează A − B și interpreteaz-o. Vezi soluția de referință pentru un exemplu complet de formatare.

La final adaugă:

```python
def main():
    students = collect_students()
    display_results(students)


if __name__ == "__main__":
    main()
```

**Oprește-te:** explică de ce `main()` nu trebuie să pornească atunci când testele importă funcțiile. Rulează exemplul Alice/Bob și apoi un scenariu cu un singur grup, ca să verifici mesajul de rezultat indisponibil.

### Pasul 7 — Testele

În `test_grade_tracker.py`, înlocuiți pe rând fiecare `skipTest`. Rulează după fiecare pas `python -m unittest -v`: urmărește numărul de teste rulate și cele încă omise.

1. Note tipice și limite: de exemplu `self.assertEqual(calculate_grade(90), "A")` și `self.assertEqual(calculate_grade(89), "B")`.
2. Scoruri invalide: folosește `with self.assertRaises(ValueError):` pentru `-1` și `101`.
3. Schimbare: verifică un rezultat pozitiv, unul negativ și zero.
4. Medii: folosește cel puțin doi studenți în A și unul în B; verifică și `self.assertIsNone(mean_change(students, "C"))` pentru un grup absent.
5. Interpretare: verifică sub 5, exact 5, sub 10, exact 10 și o valoare negativă.

**Întreabă:** „De ce e mai simplu să testăm aceste funcții decât întregul program interactiv?” Explică aserțiunile și faptul că testele omise nu verifică încă nimic. La final, niciun test nu ar trebui să mai fie omis.

## Verificare și încheiere

- Introdu `abc`, `-1`, `101` și apoi un scor valid; pentru grup și pentru continuare încearcă o valoare greșită înaintea uneia valide.
- Verifică exemplul Alice/Bob și apoi un scenariu cu doar grupul A: aplicația trebuie să afișeze media A, dar să spună că media B și diferența sunt indisponibile.
- Întreabă unde ar fi în proiect funcțiile pentru colectarea ratingurilor, calculul schimbării și interpretarea efectului. Reamintește ordinea fazelor și pragurile **proiectului**, nu ale exercițiului.
