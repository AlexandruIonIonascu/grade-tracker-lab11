# Grade Tracker — ghid pentru demonstrația live

Ghid pentru rezolvarea împreună a exercițiului 12 din [Loops Lab](https://github.com/AlexandruIonIonascu/Loops_lab_2026), extins cu tratarea inputului invalid și teste unitare. Scopul nu este să dictezi soluția, ci să o construiești incremental, oprindu-te la momentele de mai jos pentru ca studenții să explice ce urmează și de ce.

## Fișiere

- `cerinta.py` — cerința exercițiului și extensiile opționale.
- `grade_tracker.py` — soluția completă, pentru referință; rulează cu `python grade_tracker.py`.
- `test_grade_tracker.py` — scheletul testelor, de completat pas cu pas în timpul demonstrației. Inițial, testele sunt marcate explicit ca omise; înlocuiește fiecare `skipTest` cu aserțiunile cerute.

Soluția completă și exemplul de teste din acest README sunt vizibile în repo-ul public. Dacă vrei să nu le arăți înainte de demonstrație, folosește o copie separată sau lucrează într-un fișier gol și deschide referința doar când ai nevoie.

## Rezultatul urmărit

La final, studenții ar trebui să poată explica și modifica un program care:

- calculează nota pentru scoruri de la 0 la 100;
- procesează mai mulți studenți într-un `while`;
- respinge inputul care nu este număr întreg și scorurile în afara intervalului;
- raportează numărul de studenți și media clasei;
- testează separat funcția de calcul al notei cu `unittest`.

Păstrează numele `calculate_grade(score)` din tema de la Functions/Loops. `grade_student(score)` din exercițiul opțional de unit testing face același rol; nu folosi ambele nume în aceeași demonstrație.

## Plan pentru un lab de 90 de minute

| Timp | Activitate |
| --- | --- |
| 0–15 min | Încheierea exercițiilor de `unittest` și discutarea aserțiunilor folosite |
| 15–22 min | Discuție scurtă despre proiect: cerințe, funcții pure și ce ar putea testa |
| 22–27 min | Recitirea cerinței 12; studenții prezic pașii și datele de care au nevoie |
| 27–65 min | Rezolvare incrementală: funcții, buclă, acumulare, validare și excepții |
| 65–82 min | Scrierea și rularea testelor pentru `calculate_grade` |
| 82–90 min | Test manual complet, întrebări și recapitularea conceptelor |

Dacă partea de `unittest` durează mai mult, scurtează conversația despre proiect, nu grăbi pașii de programare. Listele și validarea strictă a răspunsului `yes/no` sunt extensii opționale.

## Înainte de lab

- Deschide cerința `Part3_Homework/12_homework.py` și tema anterioară cu `calculate_grade`.
- Deschide `cerinta.py`. Folosește `grade_tracker.py` ca referință, iar pentru scrierea live pornește de la un fișier gol separat sau de la un schelet minimal.
- Deschide `test_grade_tracker.py`: vei înlocui treptat fiecare `skipTest` cu teste. Asigură-te că fișierul importat de teste conține soluția construită live sau soluția de referință.
- Cere studenților să ruleze exemplele pe măsură ce construiți programul. Păstrează un exemplu de verificare: Alice — 85, Bob — 92; media trebuie să fie `88.5`.

## Demonstrația pas cu pas

### 1. Reconstruiește funcția de notare — oprește-te aici prima dată

Întreabă: „Ce valori dau A, B, C, D și F? Ce scoruri sunt la limite? Ce ar trebui să se întâmple cu `-1` sau `101`?” Lasă studenții să amintească funcția din tema anterioară înainte să scrii codul.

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

**Explică:** verificarea intervalului se face prima; apoi pragurile sunt evaluate descrescător. Funcția primește o valoare și întoarce o notă — nu citește input și nu afișează rezultate, deci este ușor de testat. `raise ValueError` exprimă faptul că un scor în afara intervalului nu este valid.

**Întrebări de verificare:** Ce întoarce `calculate_grade(90)`? Dar `calculate_grade(89)`? De ce `score >= 90` este înainte de `score >= 80`?

### 2. Adaugă raportul unui student

Cere-le să identifice datele de care are nevoie raportul și ce trebuie să facă funcția cu ele. Apoi adaugă:

```python
def display_report(name, score, grade):
    print("\nGrade Report:")
    print(f"Name: {name}")
    print(f"Score: {score}")
    print(f"Grade: {grade}")
```

**Explică:** funcția primește valorile ca parametri; nu recalculează nota și nu cere input. Separarea face fiecare funcție responsabilă pentru un singur lucru.

### 3. Construiește bucla pentru mai mulți studenți

Înainte de cod, întreabă: „Ce valori trebuie păstrate de la un student la următorul?” Scrie inițializările **înainte** de buclă și discută de ce sunt acolo.

```python
def main():
    number_of_students = 0
    sum_of_scores = 0

    while True:
        name = input("Please enter the student's name: ")
        score = get_score(name)
        grade = calculate_grade(score)
        display_report(name, score, grade)

        number_of_students += 1
        sum_of_scores += score

        answer = input("Would you like to enter another student? (yes/no): ").lower()
        if answer == "no":
            break

    print(f"\nYou processed {number_of_students} students.")
    print(f"Class average score: {sum_of_scores / number_of_students}")
```

**Oprește-te după primul student:** roagă-i să urmărească valorile lui `number_of_students` și `sum_of_scores`. Întreabă ce se strică dacă actualizările se mută în afara buclei sau dacă variabilele sunt inițializate în interior.

**Explică:** `while True` continuă până când `break` este executat; `.lower()` face ca `NO` și `No` să fie tratate ca `no`. Cerința obligatorie cere oprirea la `no`; verificarea și reîntrebarea pentru răspunsuri în afara `yes/no` sunt bonus, nu blocați demonstrația pe asta.

### 4. Adaugă validarea inputului și excepțiile

Întreabă: „Ce se întâmplă dacă utilizatorul scrie `eighty` în `int(input(...))`? Este același lucru cu introducerea lui `120`?” Evidențiază diferența: primul eșuează la conversie; al doilea este un întreg, dar e în afara intervalului.

Adaugă funcția de mai jos înainte de `main()`:

```python
def get_score(name):
    while True:
        try:
            score = int(input(f"Please enter {name}'s score (0-100): "))
            calculate_grade(score)
        except ValueError:
            print("Please enter a whole-number score between 0 and 100.")
        else:
            return score
```

**Explică și oprește-te:**

- `try` cuprinde conversia și validarea; fiecare poate ridica `ValueError`.
- `except` afișează mesajul și bucla reîncearcă inputul.
- `else` rulează numai dacă nu s-a produs excepție; `return` încheie funcția când scorul e valid.
- `calculate_grade(score)` este apelată aici pentru a reutiliza regula de validare. Nota este calculată din nou în `main()` pentru raport; întreabă dacă observă această repetare și discută că, pentru un program mai mare, am putea returna nota împreună cu scorul.

**Testează manual după pasul 5:** introdu `abc`, apoi `120`, apoi `92`. Nu trece la teste automate până nu pot explica de ce primele două valori reiau bucla.

### 5. Leagă programul de rularea testelor

Pune apelul programului la finalul lui `grade_tracker.py`:

```python
if __name__ == "__main__":
    main()
```

**Oprește-te:** explică faptul că testele vor importa `calculate_grade`. Fără această condiție, importul ar putea porni programul și bloca testele cerând input.

Rulează aplicația cu `python grade_tracker.py` și verifică exemplul cu două persoane. Apoi cere studenților un caz de input greșit și unul care verifică media.

### 6. Scrie testele pentru funcția pură

Cere mai întâi clasei să propună valori tipice, limitele fiecărei note și intrări invalide. Arată cum `subTest` indică exact scorul care a eșuat.

În `test_grade_tracker.py`, înlocuiește pe rând fiecare `skipTest` cu teste. Începe cu scorurile obișnuite, apoi completează limitele și cazurile invalide. Mai jos este un exemplu de rezolvare pentru ultimele două categorii; păstrează și testul pentru scorurile obișnuite din schelet.

```python
import unittest
from grade_tracker import calculate_grade


class TestCalculateGrade(unittest.TestCase):
    def test_grade_boundaries(self):
        cases = [
            (0, "F"), (59, "F"), (60, "D"), (69, "D"),
            (70, "C"), (79, "C"), (80, "B"), (89, "B"),
            (90, "A"), (100, "A"),
        ]
        for score, expected in cases:
            with self.subTest(score=score):
                self.assertEqual(calculate_grade(score), expected)

    def test_scores_outside_range_raise_value_error(self):
        for score in (-1, 101):
            with self.subTest(score=score):
                with self.assertRaises(ValueError):
                    calculate_grade(score)


if __name__ == "__main__":
    unittest.main()
```

**Oprește-te și explică:** testele apelează direct funcția, fără `input()`; `assertEqual` verifică rezultatul, iar `assertRaises` verifică un comportament invalid așteptat. Testele pentru `get_score` ar necesita simularea inputului, deci nu le adăuga în această demonstrație introductivă.

Rulează din directorul repo-ului:

```bash
python -m unittest -v
```

## Încheiere

Cere unui student să explice, fără să citească din cod:

1. De ce `number_of_students` este inițializat înainte de `while`?
2. De ce `get_score` are nevoie de `while True`?
3. Care este diferența dintre `except` și `else` aici?
4. Ce testează `assertRaises(ValueError)`?
5. Unde ai adăuga o listă de scoruri și un `for` pentru a calcula scorul maxim?

Ca extensie dacă rămâne timp: stocați scorurile într-o listă, calculați media cu un `for` și găsiți nota maximă. Păstrați această parte separată de cerința obligatorie, ca să încheiați demonstrația cu bucla principală, validarea și testele funcționale clare.