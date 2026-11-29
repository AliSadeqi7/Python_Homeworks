
# Lab 1 - Collection Operations


# 1. Create a list of 10 student scores
scores = [85, 45, 90, 65, 55, 78, 95, 60, 45, 80]

print("Student Scores:", scores)


# 2. Calculate Minimum, Maximum and Average
minimum = min(scores)
maximum = max(scores)
average = sum(scores) / len(scores)

print("\nMinimum Score:", minimum)
print("Maximum Score:", maximum)
print("Average Score:", average)


# 3. Create a new list using List Comprehension
passed_students = [score for score in scores if score >= 60]

print("\nScores >= 60:", passed_students)


# 4. Convert List to Set
unique_scores = set(scores)

print("\nUnique Scores:", unique_scores)


# 5. Create a Dictionary (Student ID : Student Name)
students = {
    101: "Ali",
    102: "Ahmad",
    103: "Mohammad",
    104: "Hassan",
    105: "Karim",
    106: "Omid",
    107: "Farid",
    108: "Sami",
    109: "Jawad",
    110: "Bilal"
}

print("\nStudent Dictionary:", students)


# 6. Search for one Student by ID
search_id = 103

if search_id in students:
    print("\nStudent Found:", students[search_id])
else:
    print("\nStudent Not Found!")


# 7. Sort Student Records by Score
student_records = list(zip(students.values(), scores))

sorted_records = sorted(student_records, key=lambda x: x[1])

print("\nStudents Sorted by Score:")

for name, score in sorted_records:
    print(name, ":", score)


# 8. Use enumerate()
print("\nStudent Scores with Index:")

for index, score in enumerate(scores, start=1):
    print(index, ":", score)



print("\nStudent Names and Scores:")

for name, score in zip(students.values(), scores):
    print(name, ":", score)
