# Tutoring Program Grade Tracker — Practice Exercise

This is a **practice exercise** that mirrors the structure of the end-of-semester project (Evaluative Conditioning): the same phases, the same reusable input helper, the same kind of pure functions and unit tests. The topic, data and thresholds are different on purpose. It is **not** a solution for the final project.

Write the application in **`app.py`** and the unit tests in **`tests.py`**. Run the program with `python app.py` and the tests with `python tests.py`.

---

## Scenario

A university runs a **tutoring program**. Each student takes a quiz before the program (**initial score**) and the same quiz after it (**final score**), both from `0` to `100`. Your program collects the scores, runs the (simulated) tutoring program, and reports how much the students improved on average.

---

## Requirements

### Fixed data

The tutoring program has **4 fixed sessions**, always shown in this order:

| # | Topic | Activity |
|---|---|---|
| 1 | Variables and data types | Predict the output of 5 short snippets |
| 2 | Conditionals | Fix a broken if/elif chain |
| 3 | Loops | Trace a while loop on paper |
| 4 | Exceptions | Make input() crash, then handle it |

### Phases

1. **Phase 1 — Enrollment and initial scores**
   - For each student ask for the **name** and the **initial score** (`0–100`).
   - After each student ask `Add another student? (yes/no):` and repeat with a `while` loop until the answer is `no`. Accept upper and lower case. At least one student is always entered.
2. **Phase 2 — Tutoring program**
   - Loop through the 4 sessions with a `for` loop and display each one, e.g. `Session 1/4: Variables and data types --- Predict the output of 5 short snippets`.
   - After each session pause with `input("Press Enter when the session is finished...")`. You do not store what is typed here.
3. **Phase 3 — Final scores**
   - Ask for the **final score** (`0–100`) of every student entered in Phase 1, **reusing the same function** you wrote for the initial scores.

### Calculations

**Step 1 — Change per student**

```text
change = final_score - initial_score
```

**Step 2 — Average change** (pure function)

```text
average_change = sum of all changes / number of students
```

**Step 3 — Interpretation** (pure function, **must be unit tested**)

| `average_change` | Interpretation |
|---|---|
| `>= 10` | `Strong` |
| `>= 5` and `< 10` | `Moderate` |
| `< 5` | `Weak / None` |

> The thresholds are invented for this exercise and have no scientific meaning. The final project uses different thresholds.

### Output

At the end display:

- For each student: **name**, **initial** and **final** score, and **change** (with sign).
- The **number of students**.
- The **average change** and its **interpretation**.

### Input validation

- Scores must be whole numbers from `0` to `100`. For anything else show an error message and ask again.
- Use **one reusable function** for all numeric input, e.g. `read_int_in_range(prompt, low, high)`, with `try/except ValueError` inside a `while` loop.
- The `yes/no` question must also be asked again until the answer is valid.

### Non-functional requirements

- Modular code: pure calculation functions (no `input()` / `print()` inside), input helpers, one function per phase, and a `main()` that only coordinates the phases.
- Unit tests in `tests.py` for every pure function: typical values and **boundary values**.

---

## Example run

```text
Starting Tutoring Program Grade Tracker...
--- Phase 1: Enrollment and initial scores ---
Student name: Alice
Initial score for Alice (0-100): 60
Add another student? (yes/no): yes
Student name: Bob
Initial score for Bob (0-100): abc
That is not a whole number. Try again.
Initial score for Bob (0-100): 70
Add another student? (yes/no): no

--- Phase 2: Tutoring program ---
Session 1/4: Variables and data types --- Predict the output of 5 short snippets
Press Enter when the session is finished...

Session 2/4: Conditionals --- Fix a broken if/elif chain
Press Enter when the session is finished...

Session 3/4: Loops --- Trace a while loop on paper
Press Enter when the session is finished...

Session 4/4: Exceptions --- Make input() crash, then handle it
Press Enter when the session is finished...

--- Phase 3: Final scores ---
Final score for Alice (0-100): 75
Final score for Bob (0-100): 120
The number must be between 0 and 100. Try again.
Final score for Bob (0-100): 75

=== Tutoring Program Results ===
Alice: Initial = 60, Final = 75 | Change = +15
Bob: Initial = 70, Final = 75 | Change = +5

Students: 2
Average change: +10.00 -> Strong
```

Calculation: the changes are `+15` and `+5`; the average is `(15 + 5) / 2 = 10`, which is `>= 10`, so `Strong`.

---

## Optional extensions

- Reject empty student names.
- Show the student with the highest final score.
- Show each student's final letter grade (`90+` A, `80–89` B, `70–79` C, `60–69` D, below `60` F) with a pure function that raises `ValueError` outside `0–100`.
