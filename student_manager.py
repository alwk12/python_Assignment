from student import Student
from course import Course


class StudentManager:
    def __init__(self):
        self.students = {}
        self.courses = {}

    def add_student(self, student_id, name):
        if student_id in self.students:
            raise ValueError("A student with that ID already exists")
        self.students[student_id] = Student(student_id, name)

    def create_course(self, course_code, title):
        if course_code in self.courses:
            raise ValueError("A course with that code already exists")
        self.courses[course_code] = Course(course_code, title)

    def enroll_student(self, student_id, course_code):
        if student_id not in self.students:
            raise ValueError("Student not found")
        if course_code not in self.courses:
            raise ValueError("Course not found")
        added = self.courses[course_code].enroll_student(self.students[student_id])
        if not added:
            raise ValueError("Student is already enrolled in this course")

    def record_grade(self, student_id, course_code, score):
        if student_id not in self.students:
            raise ValueError("Student not found")
        if course_code not in self.courses:
            raise ValueError("Course not found")
        student = self.students[student_id]
        if student not in self.courses[course_code].enrolled_students:
            raise ValueError("Student is not enrolled in this course")
        student.add_grade(course_code, score)

    def get_top_student(self):
        best_student = None
        best_average = -1
        for student in self.students.values():
            average = student.get_average()
            if average > best_average:
                best_average = average
                best_student = student
        return best_student

    def get_course_average(self, course_code):
        if course_code not in self.courses:
            raise ValueError("Course not found")
        return self.courses[course_code].get_class_average()
