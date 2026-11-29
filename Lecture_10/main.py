
import sqlite3

# 1. Connect to database (creates university.db)
conn = sqlite3.connect("university.db")

# Create a cursor
cursor = conn.cursor()

# 2. Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    department TEXT NOT NULL,
    semester INTEGER
)
""")

# 3. Insert at least five students using parameterized queries
students = [
    (1, "Ahmad", "Information Systems", 2),
    (2, "Ali", "Computer Science", 3),
    (3, "Sara", "Information Systems", 2),
    (4, "Omar", "Business", 4),
    (5, "Maryam", "Computer Science", 1)
]

cursor.executemany("""
INSERT OR IGNORE INTO students
(student_id, full_name, department, semester)
VALUES (?, ?, ?, ?)
""", students)

conn.commit()

# 4. Display all records
print("\n--- All Students ---")
cursor.execute("SELECT * FROM students")
for student in cursor.fetchall():
    print(student)

# 5. Search students by semester
search_semester = 2

print(f"\n--- Students in Semester {search_semester} ---")
cursor.execute(
    "SELECT * FROM students WHERE semester = ?",
    (search_semester,)
)

for student in cursor.fetchall():
    print(student)

# 6. Update one student's department
cursor.execute("""
UPDATE students
SET department = ?
WHERE student_id = ?
""", ("Software Engineering", 1))

conn.commit()

print("\n--- After Updating Student ---")
cursor.execute("SELECT * FROM students")
for student in cursor.fetchall():
    print(student)

# 7. Delete one record by ID
cursor.execute(
    "DELETE FROM students WHERE student_id = ?",
    (5,)
)

conn.commit()

# 8. Print final table contents
print("\n--- Final Students Table ---")
cursor.execute("SELECT * FROM students")

for student in cursor.fetchall():
    print(student)

# Close database connection
conn.close()
