
import re


class Student:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.grades = []
    def add_grade(self, grade):
        self.grades.append(grade)
    def average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
    def grades_tuple(self):
        return tuple(self.grades)

student1 = Student("Alice", "alice@example.com")
student1.add_grade(85)
student2 = Student("Bob", "bob@example.com")
student2.add_grade(90)
student3 = Student("Charlie", "charlie@example.com")
student3.add_grade(95)

student1.add_grade(88)
student1.add_grade(92)
student2.add_grade(85)
student2.add_grade(87)
student3.add_grade(93)
student3.add_grade(97)

student1.display_info()
print(f"Average Grade: {student1.average_grade()}")

student2.display_info()
print(f"Average Grade: {student2.average_grade()}")

student3.display_info()
print(f"Average Grade: {student3.average_grade()}")

student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
}
def get_student_by_email(email):
    return student_dict.get(email, None)

unique_grades = set()
for student in student_dict.values():
    unique_grades.update(student.grades)
print(f"Unique Grades: {unique_grades}")

grades_tuple = student1.grades_tuple()
try:
    grades_tuple[0] = 100
except TypeError as e:
    print(f"Error: {e} - Tuples are immutable and cannot be changed.")

for student in student_dict.values():
    if student.grades:
        student.grades.pop()

for student in student_dict.values():
    if student.grades:
        print(f"{student.name}'s first grade: {student.grades[0]}, last grade: {student.grades[-1]}")

for student in student_dict.values():
    print(f"{student.name}'s number of grades: {len(student.grades)}")

email_pattern = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w+$")

for student in student_dict.values():
    if email_pattern.match(student.email):
        print(f"{student.email} is a valid email.")
    else:
        print(f"{student.email} is not a valid email.")

count_above_90 = sum(1 for student in student_dict.values() for grade in student.grades if grade > 90)
print(f"Number of grades above 90: {count_above_90}")