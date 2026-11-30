
students = []


def calculate_average(student):
    total_scores = 0
    total_units = 0

    for grade in student["grades"]:
        total_scores += grade["score"] * grade["units"]
        total_units += grade["units"]

    if total_units == 0:
        return 0

    return total_scores / total_units


def add_student():
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")

    grades = []

    number_of_courses = int(input("Enter number of courses: "))

    for i in range(number_of_courses):
        print(f"\nCourse {i + 1}")

        score = float(input("Enter score: "))
        units = int(input("Enter units: "))

        if score < 0 or score > 20 or units <= 0:
            print("Invalid score or units. Try again.")
            return

        grades.append({
            "score": score,
            "units": units
        })

    student = {
        "first_name": first_name,
        "last_name": last_name,
        "grades": grades
    }

    students.append(student)

    print("Student added successfully!")


def show_all_students():
    if not students:
        print("No students registered.")
        return

    print("\n--- Students Average Grades ---")

    for student in students:
        average = calculate_average(student)

        print(
            f"{student['first_name']} "
            f"{student['last_name']} : {average:.2f}"
        )


def sort_students():
    if not students:
        print("No students registered.")
        return

    sorted_students = sorted(
        students,
        key=calculate_average,
        reverse=True
    )

    print("\n--- Students Sorted By Average ---")

    for student in sorted_students:
        average = calculate_average(student)

        print(
            f"{student['first_name']} "
            f"{student['last_name']} : {average:.2f}"
        )


def show_highest_average():
    if not students:
        print("No students registered.")
        return

    student = max(students, key=calculate_average)

    print("\n--- Highest Average ---")
    print(f"Name: {student['first_name']} {student['last_name']}")
    print(f"Average: {calculate_average(student):.2f}")


def show_lowest_average():
    if not students:
        print("No students registered.")
        return

    student = min(students, key=calculate_average)

    print("\n--- Lowest Average ---")
    print(f"Name: {student['first_name']} {student['last_name']}")
    print(f"Average: {calculate_average(student):.2f}")


def show_probation_students():
    if not students:
        print("No students registered.")
        return

    probation_students = [
        student for student in students
        if calculate_average(student) < 12
    ]

    print("\n--- Probation Students ---")

    if not probation_students:
        print("No probation students found.")
        return

    for student in probation_students:
        average = calculate_average(student)

        print(
            f"{student['first_name']} "
            f"{student['last_name']} : {average:.2f}"
        )


# Main Menu

while True:
    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. Show All Students")
    print("3. Sort Students By Average")
    print("4. Show Highest Average")
    print("5. Show Lowest Average")
    print("6. Show Probation Students")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_all_students()

    elif choice == "3":
        sort_students()

    elif choice == "4":
        show_highest_average()

    elif choice == "5":
        show_lowest_average()

    elif choice == "6":
        show_probation_students()

    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
