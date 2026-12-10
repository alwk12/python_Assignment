from student_manager import StudentManager


def show_menu():
    print("\n===== Student Management System =====")
    print("1. Add student")
    print("2. Create course")
    print("3. Enroll student in course")
    print("4. Record grade")
    print("5. Show top student")
    print("6. Show course average")
    print("7. List all students")
    print("8. List all courses")
    print("9. Exit")


def main():
    manager = StudentManager()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            student_id = input("Student ID: ").strip()
            name = input("Student name: ").strip()
            try:
                manager.add_student(student_id, name)
                print("Student added")
            except ValueError as error:
                print("Error:", error)

        elif choice == "2":
            course_code = input("Course code: ").strip()
            title = input("Course title: ").strip()
            try:
                manager.create_course(course_code, title)
                print("Course created")
            except ValueError as error:
                print("Error:", error)

        elif choice == "3":
            student_id = input("Student ID: ").strip()
            course_code = input("Course code: ").strip()
            try:
                manager.enroll_student(student_id, course_code)
                print("Student enrolled")
            except ValueError as error:
                print("Error:", error)

        elif choice == "4":
            student_id = input("Student ID: ").strip()
            course_code = input("Course code: ").strip()
            score_text = input("Score: ").strip()
            try:
                score = float(score_text)
            except ValueError:
                print("Error: score must be a number")
                continue
            try:
                manager.record_grade(student_id, course_code, score)
                print("Grade recorded")
            except ValueError as error:
                print("Error:", error)

        elif choice == "5":
            top = manager.get_top_student()
            if top is None:
                print("There are no students yet")
            else:
                print("Top student:", top)

        elif choice == "6":
            course_code = input("Course code: ").strip()
            try:
                average = manager.get_course_average(course_code)
                print("Class average for", course_code, "is", round(average, 1), "%")
            except ValueError as error:
                print("Error:", error)

        elif choice == "7":
            if len(manager.students) == 0:
                print("No students yet")
            for student in manager.students.values():
                print(student)

        elif choice == "8":
            if len(manager.courses) == 0:
                print("No courses yet")
            for course in manager.courses.values():
                print(course.course_code, "-", course.title, "| Enrolled:", len(course.enrolled_students))

        elif choice == "9":
            print("Goodbye")
            break

        else:
            print("Invalid choice, try again")


main()
