
# Lab 2 — Course Registration Data Model

# Step 1: Create student dictionary
students: dict[int, dict[str, str | set[str]]] = {
    101: {
        "name": "Ahmad",
        "courses": {"CS101", "DB201"}
    },
    102: {
        "name": "Ali",
        "courses": {"CS101", "PY101"}
    },
    103: {
        "name": "Mohammad",
        "courses": {"DB201", "NET301"}
    }
}

# Step 2: Add a course
students[101]["courses"].add("PY101")

# Step 3: Drop a course
students[101]["courses"].discard("DB201")

# Step 4: Prevent duplicate registration
students[101]["courses"].add("CS101")
students[101]["courses"].add("CS101")

# Step 5: Find common courses between two students
student1: set[str] = students[101]["courses"]
student2: set[str] = students[102]["courses"]

common_courses: set[str] = student1.intersection(student2)

print("Common Courses:", common_courses)

# Step 6: List all unique courses
all_courses: set[str] = set()

for student in students.values():
    all_courses = all_courses.union(student["courses"])

print("All Unique Courses:", all_courses)

# Step 7: Display all student records
print("\n===== STUDENT REGISTRATION RECORDS =====")

for student_id, record in students.items():
    print("Student ID:", student_id)
    print("Student Name:", record["name"])
    print("Registered Courses:", record["courses"])
    print("--------------------------------")
