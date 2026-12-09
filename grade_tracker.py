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


def get_score(name):
    while True:
        try:
            score = int(input(f"Please enter {name}'s score (0-100): "))
            calculate_grade(score)
        except ValueError:
            print("Please enter a whole-number score between 0 and 100.")
        else:
            return score


def main():
    number_of_students = 0
    sum_of_scores = 0

    while True:
        name = input("Please enter the student's name: ")
        score = get_score(name)
        grade = calculate_grade(score)
        display_report(name, score, grade)

        number_of_students += 1
        sum_of_scores += score

        answer = input("Would you like to enter another student? (yes/no): ").lower()
        if answer == "no":
            break

    print(f"\nYou processed {number_of_students} students.")
    print(f"Class average score: {sum_of_scores / number_of_students}")


if __name__ == "__main__":
    main()
