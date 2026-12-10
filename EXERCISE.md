# Lab 11 — Grade Tracker

Hi all,

For this week's lab you will build a console application that helps a teacher grade a class.

The program asks how many students will be entered (a whole number from 1 to 100). For each student it asks for a name and a score between 0 and 100, then shows a grade report with the letter grade: 90–100 A, 80–89 B, 70–79 C, 60–69 D, below 60 F.

The user can make mistakes. If a value is not a number, or a score is outside 0–100, the program shows an error message and asks again, instead of crashing. The same goes for the number of students.

After the last student, the program shows how many students were processed and the class average.

The program must also have unit tests for the parts of the logic that don't depend on user input.

Write the program in **`app.py`** and the tests in **`tests.py`**. Run with `python app.py` and `python tests.py`.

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
```
