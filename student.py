class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self._grades = {}

    def add_grade(self, course_code, score):
        if score < 0 or score >= 100:
            raise ValueError("Score must be between 0 and 100")
        self._grades[course_code] = score

    def get_grade(self, course_code):
        if course_code in self._grades:
            return self._grades[course_code]
        return None

    def get_average(self):
        if len(self._grades) == 0:
            return 0.0
        total = 0
        for score in self._grades.values():
            total = total + score
        return total / len(self._grades)

    def __repr__(self):
        average = round(self.get_average(), 1)
        return "ID: " + self.student_id + " | " + self.name + " | GPA Avg: " + str(average) + "%"
