# Lab 11 — Grade Tracker: for loops, lists and exceptions

Hi all,

For this week's lab you will extend last week's program (`calculate_grade` and `display_report`) so it processes several students, validates its input with exceptions, and stores the data in lists.

Write the program in **`app.py`** and the unit tests in **`tests.py`**. Run with `python app.py` and `python tests.py`.

## Task description

**1. Fixed number of students**

- Ask the user how many students they want to enter (a whole number from `1` to `100`).
- Use a `for` loop to process each student: ask for the name and the score, then display the grade report.

**2. Exception handling**

- If the user enters a non-numeric value or a number outside the valid range, display an error message and ask again. Use `try/except ValueError` inside a `while` loop.
- This applies to the scores (`0–100`) **and** to the number of students. Write **one reusable function** for both, e.g. `read_int_in_range(prompt, low, high)`.

**3. Lists**

- Store every name in a list `names` and every score in a list `scores` (`.append()`). The score at position `i` belongs to the name at position `i`.

**4. Final summary**

After all students, display (using functions that take the lists as input):

- the total number of students processed,
- the class average (`calculate_average(scores)`, using a `for` loop),
- the highest score and who got it (`find_highest(names, scores)`, using a `for` loop over the indices).

**5. Unit tests**

Write tests in `tests.py` for the pure functions: `calculate_grade` (typical values, boundaries, `ValueError`), `calculate_average` and `find_highest`.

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
Highest score: 92 (Bob)
```

## Example output (invalid input)

```text
How many students do you want to enter? 2

Enter student's name: Alice
Enter Alice's score: 110
Invalid number! Please enter a number between 0 and 100.
Enter Alice's score: eighty-five
Invalid input! Please enter a valid whole number.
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
Highest score: 95 (Bob)
```
