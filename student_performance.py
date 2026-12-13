
# Student Performance Analyzer

students = {}

def add_student():
    name = input("Enter student name: ")

    marks = []

    for i in range(1, 4):
        mark = float(input(f"Enter subject {i} marks: "))
        marks.append(mark)

    students[name] = marks

    print("Student added successfully!")


def calculate_average(marks):
    return sum(marks) / len(marks)


def calculate_grade(average):

    if average >= 90:
        return "A"

    elif average >= 75:
        return "B"

    elif average >= 60:
        return "C"

    elif average >= 40:
        return "D"

    else:
        return "Fail"


def display_students():

    if not students:
        print("No student records found.")
        return

    for name, marks in students.items():

        average = calculate_average(marks)
        grade = calculate_grade(average)

        print("\nStudent Name:", name)
        print("Marks:", marks)
        print("Average:", round(average, 2))
        print("Grade:", grade)


def find_topper():

    if not students:
        print("No student records found.")
        return

    topper = max(
        students,
        key=lambda name: calculate_average(students[name])
    )

    print("Topper:", topper)
    print("Average:", calculate_average(students[topper]))


while True:

    print("\n===== STUDENT PERFORMANCE ANALYZER =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Find Topper")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        find_topper()

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
