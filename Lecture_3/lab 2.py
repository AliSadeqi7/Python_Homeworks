
import csv


students = [
    {"student_id": "101", "name": "Ahmad Khan", "midterm": 75, "final": 85},
    {"student_id": "102", "name": "Ali Ahmad", "midterm": 60, "final": 70},
    {"student_id": "103", "name": "Mohammad, Rahimi", "midterm": 40, "final": 45},
    {"student_id": "104", "name": "John Smith!", "midterm": 90, "final": 95},
    {"student_id": "105", "name": "Abdul Wahid", "midterm": 55, "final": 65}
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["student_id", "name", "midterm", "final"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(students)

print("students.csv created successfully!")

results = []

with open("students.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for student in reader:

        midterm = float(student["midterm"])
        final = float(student["final"])

        # Step 3: Calculate total and average
        total = midterm + final
        average = total / 2

        result = {
            "student_id": student["student_id"],
            "name": student["name"],
            "midterm": midterm,
            "final": final,
            "total": total,
            "average": average
        }

        results.append(result)



print("\n===== STUDENT GRADEBOOK =====")

for student in results:
    print("ID:", student["student_id"])
    print("Name:", student["name"])
    print("Midterm:", student["midterm"])
    print("Final:", student["final"])
    print("Total:", student["total"])
    print("Average:", student["average"])
    print("------------------------")


# Step 5: Display students who passed
threshold = 50

print("\n===== PASSED STUDENTS =====")

for student in results:
    if student["average"] >= threshold:
        print(student["name"], "- Average:", student["average"])


# Step 6: Write calculated results into results.csv
with open("results.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = [
        "student_id",
        "name",
        "midterm",
        "final",
        "total",
        "average"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(results)

print("\nresults.csv created successfully!")
