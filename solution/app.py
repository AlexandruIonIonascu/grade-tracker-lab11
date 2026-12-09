TUTORING = "tutoring"
SELF_STUDY = "self-study"

SESSIONS = [
    {"topic": "Variables and data types", "activity": "Predict the output of 5 short snippets"},
    {"topic": "Conditionals", "activity": "Fix a broken if/elif chain"},
    {"topic": "Loops", "activity": "Trace a while loop on paper"},
    {"topic": "Exceptions", "activity": "Make input() crash, then handle it"},
]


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


def calculate_change(before, after):
    return after - before


def mean_change(students, group):
    changes = []
    for student in students:
        if student["group"] == group:
            changes.append(calculate_change(student["before"], student["after"]))
    if not changes:
        return None
    return sum(changes) / len(changes)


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


def main():
    print("Starting Tutoring Program Grade Tracker...")
    students = collect_students()
    run_tutoring_program()
    collect_final_scores(students)
    display_results(students)


if __name__ == "__main__":
    main()
