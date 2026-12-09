SESSIONS = [
    {"topic": "Variables and data types", "activity": "Predict the output of 5 short snippets"},
    {"topic": "Conditionals", "activity": "Fix a broken if/elif chain"},
    {"topic": "Loops", "activity": "Trace a while loop on paper"},
    {"topic": "Exceptions", "activity": "Make input() crash, then handle it"},
]


def calculate_change(before, after):
    return after - before


def average_change(students):
    total = 0
    for student in students:
        total += calculate_change(student["before"], student["after"])
    return total / len(students)


def interpret_effect(average):
    if average >= 10:
        return "Strong"
    if average >= 5:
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
        before = read_int_in_range(f"Initial score for {name} (0-100): ", 0, 100)
        students.append({"name": name, "before": before, "after": None})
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
    for student in students:
        change = calculate_change(student["before"], student["after"])
        print(
            f"{student['name']}: Initial = {student['before']}, "
            f"Final = {student['after']} | Change = {change:+}"
        )

    average = average_change(students)
    print(f"\nStudents: {len(students)}")
    print(f"Average change: {average:+.2f} -> {interpret_effect(average)}")


def main():
    print("Starting Tutoring Program Grade Tracker...")
    students = collect_students()
    run_tutoring_program()
    collect_final_scores(students)
    display_results(students)


if __name__ == "__main__":
    main()
