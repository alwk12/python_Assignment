class Course:
    def __init__(self, course_code, title):
        self.course_code = course_code
        self.title = title
        self.enrolled_students = []

    def enroll_student(self, student):
        for s in self.enrolled_students:
            if s.student_id == student.student_id:
                return False
        self.enrolled_students.append(student)
        return True

    def get_class_average(self):
        total = 0
        for student in self.enrolled_students:
            grade = student.get_grade(self.course_code)
            if grade is not None:
                total = total + grade
        if len(self.enrolled_students) == 0:
            return 0.0
        return total / len(self.enrolled_students)
