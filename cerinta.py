"""
Lab 11 — Student Grade Tracker: initial vs final scores

Construiește o aplicație de consolă pornind de la tema 12 din Loops Lab.
Exercițiul exersează o structură apropiată de proiectul final, dar folosește
note în loc de stimuli și evaluări. Numele și grupurile sunt exemple fictive.

1. Colectarea datelor
   Cere pentru fiecare student numele, grupul (A sau B), scorul inițial și
   scorul final. Scorurile sunt numere întregi între 0 și 100 inclusiv.
   Folosește o listă de dicționare pentru a păstra datele fiecărui student:
       {"name": "Alice", "group": "A", "before": 60, "after": 70}
   După fiecare student, întreabă dacă mai este unul (yes/no); continuă cu
   while până la „no”. Acceptă litere mari sau mici.

2. Validarea datelor
   Folosește o singură funcție pentru citirea ambelor scoruri. Cu while și
   try/except ValueError, cere din nou un scor dacă nu este întreg sau este
   în afara intervalului. Cere din nou și grupul sau răspunsul yes/no dacă
   nu sunt valide.

3. Calcul și raport
   Pentru fiecare student, afișează numele, grupul, scorurile, schimbarea
   (final - inițial) și nota finală: 90–100 A, 80–89 B, 70–79 C,
   60–69 D și 0–59 F. calculate_grade(score) ridică ValueError dacă scorul
   este în afara intervalului.
   Afișează și numărul de studenți și media scorurilor finale.

4. Comparație între grupuri
   Calculează media schimbărilor pentru grupul A și pentru grupul B.
   Diferența este media A minus media B. Interpreteaz-o cu o funcție pură:
   diferență >= 10: Strong; >= 5 și < 10: Moderate; < 5: Weak / None.
   Pragurile sunt alese doar pentru exercițiu, nu au semnificație științifică.
   Dacă lipsește un grup, afișează că media lui și diferența nu sunt
   disponibile, fără a împărți la zero.

5. Teste
   În test_grade_tracker.py completează, pas cu pas, teste pentru notă,
   schimbare, mediile grupurilor și interpretarea diferenței. Testează și
   limitele și cazurile invalide. Rulează: python -m unittest -v

Exemplu: Alice, A, 60 -> 70; Bob, B, 80 -> 75.
Schimbări: +10 și -5. Media finală: 72.50.
Media A: +10.00; media B: -5.00; diferența A - B: +15.00 -> Strong.

Opțional: adaugă mai mulți studenți în fiecare grup sau găsește scorul
final maxim cu o buclă for. Nu modifica cerințele proiectului final.
"""
