# Student Grade Calculator
# A beginner Python project that calculates a student's average mark.

PASS_MARK = 50
NUMBER_OF_SUBJECTS = 3


def get_mark(subject_number):
    """Ask for one mark and keep asking until the user enters 0 to 100."""
    while True:
        try:
            mark = float(input(f"Enter the mark for subject {subject_number} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Please enter a mark between 0 and 100.")
        except ValueError:
            print("Please enter a number, for example 75 or 62.5.")


def main():
    print("STUDENT GRADE CALCULATOR")
    print("-----------------------")

    student_name = input("Enter the student's name: ").strip()
    while not student_name:
        print("The name cannot be empty.")
        student_name = input("Enter the student's name: ").strip()

    total = 0

    for subject_number in range(1, NUMBER_OF_SUBJECTS + 1):
        mark = get_mark(subject_number)
        total = total + mark

    average = total / NUMBER_OF_SUBJECTS

    print("\nSTUDENT RESULT")
    print("--------------")
    print("Student:", student_name)
    print("Total marks:", total)
    print(f"Average mark: {average:.2f}")

    if average >= PASS_MARK:
        print("Result: PASS")
    else:
        print("Result: FAIL")


if __name__ == "__main__":
    main()
