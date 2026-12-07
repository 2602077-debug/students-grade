"""
Student Grade Calculator

Calculates the total marks, average marks and grade of a student
based on marks obtained in three subjects: Mathematics, Python and Chemistry.

Grading scheme (based on average):
    80 or above        -> Grade A
    60 to below 80     -> Grade B
    below 60           -> Grade C
"""


def get_marks(subject):
    """Prompt the user for marks in a subject until a valid number is entered."""
    while True:
        try:
            marks = float(input(f"Enter marks for {subject}: "))
            if marks < 0:
                print("Marks cannot be negative. Please try again.")
                continue
            return marks
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_total(marks_list):
    """Return the total of the given marks."""
    return sum(marks_list)


def calculate_average(total, count):
    """Return the average marks."""
    return total / count


def assign_grade(average):
    """Return the grade based on the average marks."""
    if average >= 80:
        return "A"
    elif average >= 60:
        return "B"
    else:
        return "C"


def main():
    subjects = ["Mathematics", "Python", "Chemistry"]

    print("=== Student Grade Calculator ===")
    marks = [get_marks(subject) for subject in subjects]

    total = calculate_total(marks)
    average = calculate_average(total, len(subjects))
    grade = assign_grade(average)

    print("\n--- Result ---")
    print(f"Total Marks   : {total:.2f}")
    print(f"Average Marks : {average:.2f}")
    print(f"Grade         : {grade}")


if __name__ == "__main__":
    main()
