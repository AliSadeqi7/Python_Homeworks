
import json
from pathlib import Path
from datetime import datetime


# File paths
BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "students.json"
BACKUP_DIR = BASE_DIR / "backups"


# Default empty database
def initialize_file():
    if not DATA_FILE.exists():
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump([], file, indent=4)


# Load student records
def load_students():
    initialize_file()

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            students = json.load(file)

        if not isinstance(students, list):
            raise ValueError("Invalid database format")

        for student in students:
            if not isinstance(student, dict):
                raise ValueError("Invalid student record")

            required = {"student_id", "name", "department", "semester"}

            if not required.issubset(student):
                raise ValueError("Incomplete student record")

        return students

    except (json.JSONDecodeError, ValueError) as error:
        print("Database error:", error)
        print("Please restore a valid backup.")
        return None


# Create backup before replacing database
def create_backup():
    if not DATA_FILE.exists():
        return

    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_file = BACKUP_DIR / f"students_backup_{timestamp}.json"

    backup_file.write_text(
        DATA_FILE.read_text(encoding="utf-8"),
        encoding="utf-8"
    )

    print("Backup created successfully!")


# Save student records
def save_students(students):
    create_backup()

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)

    print("Database saved successfully!")


# Validate student ID
def validate_student_id(student_id):
    return student_id.isdigit() and len(student_id) >= 3


# Find student by ID
def find_student(students, student_id):
    for student in students:
        if student["student_id"] == student_id:
            return student

    return None


# Add student
def add_student():
    students = load_students()

    if students is None:
        return

    print("\n===== ADD STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    if not validate_student_id(student_id):
        print("Invalid ID! Use at least 3 digits.")
        return

    if find_student(students, student_id):
        print("This Student ID already exists!")
        return

    name = input("Enter Student Name: ").strip()
    department = input("Enter Department: ").strip()
    semester_input = input("Enter Semester (1-12): ").strip()

    if not name or not department or not semester_input:
        print("All fields are required!")
        return

    if not semester_input.isdigit():
        print("Semester must be a number!")
        return

    semester = int(semester_input)

    if not 1 <= semester <= 12:
        print("Semester must be between 1 and 12!")
        return

    student = {
        "student_id": student_id,
        "name": name,
        "department": department,
        "semester": semester
    }

    students.append(student)

    save_students(students)

    print("Student added successfully!")


# List all students
def list_students():
    students = load_students()

    if students is None:
        return

    print("\n===== ALL STUDENTS =====")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("-------------------------")
        print("ID:", student["student_id"])
        print("Name:", student["name"])
        print("Department:", student["department"])
        print("Semester:", student["semester"])


# Search student
def search_student():
    students = load_students()

    if students is None:
        return

    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    student = find_student(students, student_id)

    if student:
        print("Student Found!")
        print("ID:", student["student_id"])
        print("Name:", student["name"])
        print("Department:", student["department"])
        print("Semester:", student["semester"])
    else:
        print("Student not found!")


# Update student
def update_student():
    students = load_students()

    if students is None:
        return

    print("\n===== UPDATE STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    student = find_student(students, student_id)

    if not student:
        print("Student not found!")
        return

    print("Leave a field empty to keep its current value.")

    name = input("New Name: ").strip()
    department = input("New Department: ").strip()
    semester_input = input("New Semester: ").strip()

    if name:
        student["name"] = name

    if department:
        student["department"] = department

    if semester_input:
        if not semester_input.isdigit():
            print("Invalid semester!")
            return

        semester = int(semester_input)

        if not 1 <= semester <= 12:
            print("Semester must be between 1 and 12!")
            return

        student["semester"] = semester

    save_students(students)

    print("Student updated successfully!")


# Delete student
def delete_student():
    students = load_students()

    if students is None:
        return

    print("\n===== DELETE STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    student = find_student(students, student_id)

    if not student:
        print("Student not found!")
        return

    confirmation = input(
        f"Delete {student['name']}? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        students.remove(student)

        save_students(students)

        print("Student deleted successfully!")
    else:
        print("Delete cancelled.")


# Main menu
def main():
    initialize_file()

    while True:

        print("\n================================")
        print(" STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. List All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            list_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run program
if __name__ == "__main__":
    main()
