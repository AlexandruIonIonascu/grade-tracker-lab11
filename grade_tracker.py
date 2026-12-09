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


def interpret_difference(difference):
    if difference >= 10:
        return "Strong"
    if difference >= 5:
        return "Moderate"
    return "Weak / None"


def read_score(prompt):
    while True:
        try:
            score = int(input(prompt))
            if score < 0 or score > 100:
                raise ValueError("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a whole-number score between 0 and 100.")
        else:
            return score


def read_group():
    while True:
        group = input("Group (A/B): ").strip().upper()
        if group in ("A", "B"):
            return group
        print("Please enter A or B.")


def read_continue():
    while True:
        answer = input("Would you like to enter another student? (yes/no): ").strip().lower()
        if answer in ("yes", "no"):
            return answer == "yes"
        print("Please enter yes or no.")


def collect_students():
    students = []
    while True:
        name = input("Student name: ")
        group = read_group()
        before = read_score("Initial score (0-100): ")
        after = read_score("Final score (0-100): ")
        students.append({"name": name, "group": group, "before": before, "after": after})
        if not read_continue():
            return students


def display_results(students):
    print("\n=== Student Results ===")
    for student in students:
        change = calculate_change(student["before"], student["after"])
        grade = calculate_grade(student["after"])
        print(
            f'{student["name"]} (group {student["group"]}): '
            f'Initial = {student["before"]}, Final = {student["after"]}, '
            f'Change = {change:+}, Final grade = {grade}'
        )

    average_final = sum(student["after"] for student in students) / len(students)
    print(f"\nStudents processed: {len(students)}")
    print(f"Average final score: {average_final:.2f}")

    mean_a = mean_change(students, "A")
    mean_b = mean_change(students, "B")
    for group, mean in (("A", mean_a), ("B", mean_b)):
        if mean is None:
            print(f"Group {group} mean change: unavailable (no students)")
        else:
            print(f"Group {group} mean change: {mean:+.2f}")

    if mean_a is None or mean_b is None:
        print("Difference A - B: unavailable (both groups are required)")
    else:
        difference = mean_a - mean_b
        print(f"Difference A - B: {difference:+.2f} -> {interpret_difference(difference)}")


def main():
    students = collect_students()
    display_results(students)


if __name__ == "__main__":
    main()
