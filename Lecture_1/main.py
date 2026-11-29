
from abc import ABC, abstractmethod


# 1. Abstract Person Base Class
class Person(ABC):

    def __init__(self, name, email):
        self.name = name
        self._email = email

    # Property to validate email
    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value or "." not in value:
            raise ValueError("Invalid email address!")
        self._email = value

    @abstractmethod
    def role_info(self):
        pass

    def __str__(self):
        return f"Name: {self.name}, Email: {self.email}"


# 2. Student Subclass
class Student(Person):

    def __init__(self, name, email, student_id):
        super().__init__(name, email)
        self.student_id = student_id

    # Method overriding
    def role_info(self):
        return f"{self.name} is a Student."

    def __str__(self):
        return f"Student ID: {self.student_id}, {super().__str__()}"


# 3. Lecturer Subclass
class Lecturer(Person):

    def __init__(self, name, email, subject):
        super().__init__(name, email)
        self.subject = subject

    # Method overriding
    def role_info(self):
        return f"{self.name} is a Lecturer teaching {self.subject}."

    def __str__(self):
        return f"Lecturer Subject: {self.subject}, {super().__str__()}"


# 4. Course Class (Composition)
class Course:

    def __init__(self, course_name, lecturer):
        self.course_name = course_name
        self.lecturer = lecturer
        self.students = []

    # Add Student Objects
    def add_student(self, student):
        if isinstance(student, Student):
            self.students.append(student)
            print(f"{student.name} added to {self.course_name}.")
        else:
            print("Only Student objects can be added!")

    def show_course(self):
        print("\nCourse Name:", self.course_name)
        print("Lecturer:", self.lecturer.name)

        print("\nStudents:")
        for student in self.students:
            print(student)

    def __str__(self):
        return f"Course: {self.course_name}, Lecturer: {self.lecturer.name}"


# 5. Create Objects
student1 = Student("Ali", "ali@gmail.com", 101)
student2 = Student("Ahmad", "ahmad@gmail.com", 102)

lecturer1 = Lecturer("Mohammad", "mohammad@gmail.com", "Python")

# 6. Create Course Object
course1 = Course("Python Programming", lecturer1)

# Add Students to Course
course1.add_student(student1)
course1.add_student(student2)

# 7. Polymorphism
people = [student1, student2, lecturer1]

print("\n--- Person Information ---")

for person in people:
    print(person.role_info())

# 8. Display Course Information
print("\n--- Course Information ---")
course1.show_course()

# 9. Display Individual Objects
print("\n--- Object Information ---")
print(student1)
print(lecturer1)
print(course1)
