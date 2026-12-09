# Lab 11 — Grade Tracker: for loops, lists and exceptions

Hi all,

For this week's lab you will write a grade tracker that processes a fixed number of students, handles invalid input with exceptions, and stores the scores in a list.

Write the program in **`app.py`** and the unit tests in **`tests.py`**. Run with `python app.py` and `python tests.py`.

## Task description

**1. Grade and report**

- `calculate_grade(score)` returns the letter grade: `90–100` A, `80–89` B, `70–79` C, `60–69` D, `0–59` F.
- `display_grade_report(name, score, grade)` prints the grade report exactly as in the examples below.

**2. Fixed number of students**

- Ask the user how many students they want to enter.
- Use a `for` loop to process each student: ask for the name and the score, then display the grade report.

**3. Exception handling**

- If the user enters a non-numeric score or a score outside the valid range (`0–100`), display an error message and ask again. Use `try/except` inside a `while` loop.
- Do the same for the number of students (it must be a whole number, at least `1`).

**4. Lists**

- Store every score in a list `scores` (`.append()`).

**5. Final summary**

After all students, display the total number of students processed and the class average. Compute the average with a function `calculate_average(scores)` that takes the list and uses a `for` loop.

**6. Unit tests**

Write tests in `tests.py` for the pure functions `calculate_grade` (typical values and boundaries) and `calculate_average`.

## Example output (valid input)

```text
How many students do you want to enter? 3

Enter student's name: Alice
Enter Alice's score: 85

Grade Report:
Name: Alice
Score: 85
Grade: B

Enter student's name: Bob
Enter Bob's score: 92

Grade Report:
Name: Bob
Score: 92
Grade: A

Enter student's name: Carol
Enter Carol's score: 78

Grade Report:
Name: Carol
Score: 78
Grade: C

Summary:
You processed 3 students.
Class Average Score: 85.0
```

## Example output (invalid input)

```text
How many students do you want to enter? 2

Enter student's name: Alice
Enter Alice's score: 110
Invalid score! Please enter a number between 0 and 100.
Enter Alice's score: eighty-five
Invalid input! Please enter a valid number.
Enter Alice's score: 85

Grade Report:
Name: Alice
Score: 85
Grade: B

Enter student's name: Bob
Enter Bob's score: 95

Grade Report:
Name: Bob
Score: 95
Grade: A

Summary:
You processed 2 students.
Class Average Score: 90.0
```
