"""
Lab 11 — Student Grade Tracker

Pornind de la tema 12 din Loops Lab, construiește un program care
procesează scorurile mai multor studenți.

1. Definește calculate_grade(score), care returnează:
   90–100: A, 80–89: B, 70–79: C, 60–69: D, 0–59: F.
   Pentru scoruri în afara intervalului 0–100, ridică ValueError.
   Funcția nu trebuie să folosească input() sau print().

2. Definește display_report(name, score, grade) pentru a afișa numele,
   scorul și nota unui student.

3. Folosește o buclă while pentru a cere numele și scorul fiecărui student,
   apoi afișează raportul. Întreabă dacă mai este un student și oprește
   bucla când răspunsul este „no”, indiferent de litere mari sau mici.

4. Folosește while și try/except ValueError pentru a cere scorul din nou
   dacă nu este un număr întreg sau nu se află între 0 și 100 inclusiv.

5. După buclă, afișează numărul de studenți și media scorurilor lor.
   De exemplu, pentru Alice cu 85 și Bob cu 92, media este 88.5.

6. În test_grade_tracker.py, scrie teste pentru calculate_grade:
   cazuri obișnuite, limitele notelor și scoruri invalide (-1 și 101).
   Rulează testele cu: python -m unittest -v

Opțional: păstrează scorurile într-o listă și folosește un for pentru
a calcula media sau scorul maxim. Verifică și răspunsul yes/no, cerând
din nou dacă nu este unul dintre cele două.
"""
