# Tutoring Program Grade Tracker — Practice Exercise

This is a **practice exercise** that mirrors the structure of the end-of-semester project (Evaluative Conditioning): the same phases, the same reusable input helper, the same kind of pure functions and unit tests. The topic, data, names and thresholds are different on purpose. It is **not** a solution for the final project.

Write the application in **`app.py`** and the unit tests in **`tests.py`**. Run the program with `python app.py` and the tests with `python tests.py`.

---

## Scenario

A university offers an optional **tutoring program**. Each student takes a quiz before the program (**initial score**) and the same quiz after it (**final score**), both from `0` to `100`. Students are in one of two groups:

- **Tutoring** — attended the tutoring sessions.
- **Self-study** — studied alone.

Your program collects the scores, runs the (simulated) tutoring program, and reports whether the tutoring group improved more than the self-study group.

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
   - For each student ask for: the **name**, the **group** (`1` = tutoring, `2` = self-study) and the **initial score** (`0–100`).
   - After each student ask `Add another student? (yes/no):` and repeat with a `while` loop until the answer is `no`. Accept upper and lower case. At least one student is always entered.
2. **Phase 2 — Tutoring program**
   - Loop through the 4 sessions with a `for` loop and display each one, e.g. `Session 1/4: Variables and data types --- Predict the output of 5 short snippets`.
   - After each session pause with `input("Press Enter when the session is finished...")`. You do not store what is typed here.
3. **Phase 3 — Final scores**
   - Ask for the **final score** (`0–100`) of every student entered in Phase 1, **reusing the same function** you wrote for the initial scores.

### Calculations

Follow these steps exactly.

**Step 1 — Change per student**

```text
change = final_score - initial_score
```

**Step 2 — Final grade per student** (pure function `calculate_grade(score)`)

| Score | Grade |
|---|---|
| 90–100 | A |
| 80–89 | B |
| 70–79 | C |
| 60–69 | D |
| 0–59 | F |

`calculate_grade` must `raise ValueError` if the score is outside `0–100`.

**Step 3 — Mean change per group**

```text
mean_change = sum of the changes in the group / number of students in the group
```

If a group has no students, its mean is **unavailable** (it is not `0`, and you must not divide by zero).

**Step 4 — Tutoring effect**

```text
effect = tutoring_mean_change - self_study_mean_change
```

If either mean is unavailable, the effect is unavailable too.

**Step 5 — Interpretation** (pure function, **must be unit tested**)

| `effect` | Interpretation |
|---|---|
| `>= 10` | `Strong` |
| `>= 5` and `< 10` | `Moderate` |
| `< 5` | `Weak / None` |

> The thresholds are invented for this exercise and have no scientific meaning. The final project uses different thresholds.

### Output

At the end display:

- For each student: **name**, **group**, **initial** and **final** score, **change** (with sign) and **final grade**.
- The **number of students** and the **average final score**.
- The **mean change** of each group (or `unavailable`).
- The **tutoring effect** and its **interpretation** (or `unavailable`).

### Input validation

- Scores and the group number must be whole numbers inside their range. For anything else show an error message and ask again.
- Use **one reusable function** for all numeric input, e.g. `read_int_in_range(prompt, low, high)`, with `try/except ValueError` inside a `while` loop.
- The `yes/no` question must also be asked again until the answer is valid.

### Non-functional requirements

- Modular code: pure calculation functions (no `input()` / `print()` inside), input helpers, one function per phase, and a `main()` that only coordinates the phases.
- Unit tests in `tests.py` for every pure function: typical values, **boundary values** and **invalid values**.

---

## Example run

```text
Starting Tutoring Program Grade Tracker...
--- Phase 1: Enrollment and initial scores ---
Student name: Alice
Group (1 = tutoring, 2 = self-study): 1
Initial score for Alice (0-100): 60
Add another student? (yes/no): yes
Student name: Bob
Group (1 = tutoring, 2 = self-study): 2
Initial score for Bob (0-100): abc
That is not a whole number. Try again.
Initial score for Bob (0-100): 85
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
Final score for Alice (0-100): 70
Final score for Bob (0-100): 120
The number must be between 0 and 100. Try again.
Final score for Bob (0-100): 80

=== Tutoring Program Results ===
Alice (tutoring): Initial = 60, Final = 70 | Change = +10 | Grade = C
Bob (self-study): Initial = 85, Final = 80 | Change = -5 | Grade = B

Students: 2
Average final score: 75.00
Tutoring mean change: +10.00
Self-study mean change: -5.00
Tutoring effect (tutoring - self-study): +15.00 -> Strong
```

Calculation: changes are `+10` and `-5`; the effect is `10 - (-5) = +15`, which is `>= 10`, so `Strong`.

---

## Optional extensions

- Reject empty student names.
- Show the student with the highest final score.
- Count how many students improved, stayed the same or got worse.
