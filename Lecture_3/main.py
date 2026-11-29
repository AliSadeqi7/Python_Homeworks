
# Practical Lab 1 — Text File Student Records

filename = "students.txt"


students = [
    "101, Ahmad, Information Systems",
    "102, Ali, Computer Science",
    "103, Mohammad, Software Engineering",
    "104, Hamid, Information Technology",
    "105, Farid, Database Management"
]

with open(filename, "w") as file:
    for student in students:
        file.write(student + "\n")

print("Student records saved successfully!")


# Step 2: Read and display all records
print("\n===== ALL STUDENT RECORDS =====")

try:
    with open(filename, "r") as file:
        records = file.readlines()

        for record in records:
            print(record.strip())

except FileNotFoundError:
    print("File does not exist!")


# Step 3: Search for a student by ID
search_id = input("\nEnter Student ID to search: ")

found = False

try:
    with open(filename, "r") as file:
        for record in file:
            data = record.strip().split(",")

            if data[0] == search_id:
                print("Student Found!")
                print("ID:", data[0])
                print("Name:", data[1])
                print("Department:", data[2])
                found = True
                break

    if not found:
        print("Student not found!")

except FileNotFoundError:
    print("File does not exist!")


# Step 4: Append a new student
new_student = "106, Zahir, Networking"

try:
    with open(filename, "a") as file:
        file.write(new_student + "\n")

    print("\nNew student added successfully!")

except FileNotFoundError:
    print("File does not exist!")


# Step 5: Count total student records
try:
    with open(filename, "r") as file:
        total_records = sum(1 for record in file)

    print("Total Student Records:", total_records)

except FileNotFoundError:
    print("File does not exist!")
