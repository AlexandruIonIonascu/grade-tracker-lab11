def calculate_grade(score):
    if score < 60:
        return "F"
    elif score < 70:
        return "D"
    elif score < 80:
        return "C"
    elif score < 90:
        return "B"
    else:
        return "A"


def calculate_average(scores):
    total = 0
    for score in scores:
        total += score
    return total / len(scores)


def display_grade_report(name, score, grade):
    print("\nGrade Report:")
    print(f"Name: {name}")
    print(f"Score: {score}")
    print(f"Grade: {grade}")


def get_student_name():
    return input("\nEnter student's name: ")


def get_student_score(student_name):
    while True:
        try:
            student_score = int(input(f"Enter {student_name}'s score: "))
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            continue
        if student_score >= 0 and student_score <= 100:
            return student_score
        print("Invalid score! Please enter a number between 0 and 100.")


def get_student_data():
    name = get_student_name()
    score = get_student_score(name)
    return name, score


def get_number_of_students():
    while True:
        try:
            number_of_students = int(input("How many students do you want to enter? "))
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            continue
        if number_of_students > 0:
            return number_of_students
        print("Invalid number! Please enter at least 1 student.")


def process_students():
    number_of_students = get_number_of_students()
    scores = []
    for _ in range(number_of_students):
        student_name, student_score = get_student_data()
        student_grade = calculate_grade(student_score)
        display_grade_report(student_name, student_score, student_grade)
        scores.append(student_score)
    return scores


def main():
    scores = process_students()
    print("\nSummary:")
    print(f"You processed {len(scores)} students.")
    print(f"Class Average Score: {calculate_average(scores):.1f}")


if __name__ == "__main__":
    main()
