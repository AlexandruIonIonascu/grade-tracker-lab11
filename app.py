# Starting point: last week's program, for ONE student.
# Extend it live. The finished version is in solution/app.py.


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


def display_report(name, score, grade):
    print("\nGrade Report:")
    print(f"Name: {name}")
    print(f"Score: {score}")
    print(f"Grade: {grade}")


# Add your new functions above main()
def main():
    name = input("Enter student's name: ")
    score = int(input(f"Enter {name}'s score: "))
    display_report(name, score, calculate_grade(score))


if __name__ == "__main__":
    main()
