
class InvalidGradeError(Exception):
    pass

def validate_grade(value):

    try:
        grade = float(value)

    except (ValueError, TypeError):
        raise InvalidGradeError("Grade must be a numeric value!")


    if grade < 0 or grade > 100:
        raise InvalidGradeError("Grade must be between 0 and 100!")

    return grade


def main():

    print("===== STUDENT GRADE VALIDATOR =====")

    while True:

        value = input("\nEnter student grade: ")

        try:
            grade = validate_grade(value)

            print("Valid Grade!")
            print("Student Grade:", grade)

        except InvalidGradeError as error:
            print("Invalid Grade:", error)

        choice = input("\nDo you want to try again? (yes/no): ").strip().lower()

        if choice != "yes":
            print("Thank you for using Grade Validator!")
            break


if __name__ == "__main__":
    main()
