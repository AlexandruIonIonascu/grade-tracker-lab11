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


def calculate_average(scores):
    total = 0
    for score in scores:
        total += score
    return total / len(scores)


def find_highest(names, scores):
    best = 0
    for i in range(len(scores)):
        if scores[i] > scores[best]:
            best = i
    return names[best], scores[best]


def read_int_in_range(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid whole number.")
        else:
            if low <= value <= high:
                return value
            print(f"Invalid number! Please enter a number between {low} and {high}.")


def main():
    number_of_students = read_int_in_range("How many students do you want to enter? ", 1, 100)

    names = []
    scores = []
    for _ in range(number_of_students):
        print()
        name = input("Enter student's name: ")
        score = read_int_in_range(f"Enter {name}'s score: ", 0, 100)
        names.append(name)
        scores.append(score)
        display_report(name, score, calculate_grade(score))

    best_name, best_score = find_highest(names, scores)
    print("\nSummary:")
    print(f"You processed {len(scores)} students.")
    print(f"Class Average Score: {calculate_average(scores):.1f}")
    print(f"Highest score: {best_score} ({best_name})")


if __name__ == "__main__":
    main()
