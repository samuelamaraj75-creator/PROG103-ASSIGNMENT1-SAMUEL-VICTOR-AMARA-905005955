# STUDENT RECORD MANAGEMENT SYSTEM (SRMS)
# Principle of Structured Programming Assignment

students = []

# Function to add student record
def add_student():
    print("\n===== ADD STUDENT RECORD =====")

    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    course = input("Enter Course: ")

    try:
        marks = float(input("Enter Marks (0 - 100): "))
    except ValueError:
        print("Invalid marks entered.")
        return

    # Grade calculation using decision structure
    if marks >= 70:
        grade = "A"
    elif marks >= 60:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    elif marks >= 40:
        grade = "D"
    else:
        grade = "F"

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "marks": marks,
        "grade": grade
    }

    students.append(student)

    print("Student record added successfully!\n")



# Function to display records
def display_students():
    print("\n===== STUDENT RECORDS =====")

    if len(students) == 0:
        print("No student records available.\n")
        return

    print(f"{'ID':<10}{'NAME':<20}{'COURSE':<20}{'MARKS':<10}{'GRADE':<10}")
    print("-" * 70)

 # Loop through student records
    for student in students:
        print(f"{student['id']:<10}{student['name']:<20}{student['course']:<20}{student['marks']:<10}{student['grade']:<10}")

    print()



# Function to search student
def search_student():
    print("\n===== SEARCH STUDENT =====")

    search_id = input("Enter Student ID to search: ")

    found = False

    for student in students:
        if student["id"] == search_id:
            print("\nStudent Found!")
            print(f"Name   : {student['name']}")
            print(f"Course : {student['course']}")
            print(f"Marks  : {student['marks']}")
            print(f"Grade  : {student['grade']}")
            found = True
            break

    if not found:
        print("Student record not found.\n")


# Function to delete student
def delete_student():
    print("\n===== DELETE STUDENT =====")

    delete_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == delete_id:
            students.remove(student)
            print("Student record deleted successfully!\n")
            return

    print("Student record not found.\n")



# Main Program Loop
while True:

    print(" STUDENT RECORD MANAGEMENT SYSTEM ")
    print("1. Add Student Record")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("\nThank you for using the system.")
        break

    else:
        print("Invalid choice. Please try again.\n")
