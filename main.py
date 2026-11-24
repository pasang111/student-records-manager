from algorithms.bubble_sort import bubble_sort
from algorithms.student_sort import sort_student_by_marks

students = [
    {"id": 101, "name": "Ram", "marks": 75},
    {"id": 102, "name": "Sita", "marks": 90},
    {"id": 103, "name": "Hari", "marks": 60},
    {"id": 104, "name": "Gita", "marks": 85}
]

def add_student(students):
    
    name = input("Enter student name: ")

    if not name:
        print("Student name cannot be empty!!")
        return

    for student in students:
        if student["name"].lower() == name.lower():
            print("Student name already exist!!")
            return

    try:
        marks = int(input("Enter your marks: "))
    except ValueError:
        print("Please enter number only !!")
        return

    if marks < 0 or marks >100:
        print("Marks must be between 0 to 100")
    
    new_id = students[-1]["id"] + 1 # Generate a new ID by adding 1 to the last student's ID

    new_student = {"id": new_id, "name": name, "marks": marks} 
    
    students.append(new_student)

    print("Student added successfully!!!")


def display_student(students):

    print("\n--- Student Records ---")

    if not students:
        print("No student records found!")
        return

    for student in students:
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Marks:", student["marks"])
        print("-------------------")


def delete_student(students):

    target_id = int(input("Enter the Student ID to delete: "))

    student = linear_search(students, target_id)

    if student:
        students.remove(student)
        print("Student deleted successfully!")
    else:
        print("Student not found")

def update_student(students):
    target_id = int(input("Enter Student ID to update: "))
    student = linear_search(students,target_id)

    if student:
        new_marks = int(input("Enter the new marks: "))
        student["marks"] = new_marks

        print("Student mark updated Successfully!")
    else:
        print("Student not found")

def show_menu():

    print("\n--- STUDENT RECORDS MANAGER ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Sort Students")
    print("7. Exit")

def get_choice():
    choice = input("Enter your choice: ")

    return choice

def linear_search(students,target_id):

    for student in students:
        if student["id"] == target_id:
            return student

    return None

def search_by_name(students,target_name):

    for student in students:
        if student["name"].lower() == target_name.lower():
            return student

    return None

results = linear_search(students,104)

if results:
    print("Student found!!")
    print("Id", results["id"])
    print("Name", results["name"])
else:
    print("Student not found")

result = search_by_name(students,"hari")

if result:
    print("Student found")
    print("Id:", result["id"])
    print("Name:", result["name"])
else:
    print("Student not found")


numbers = [5, 2, 8, 1]

sorted_numbers = bubble_sort(numbers)

print("Original list:", numbers)
print("Sorted list:", sorted_numbers)

students_with_marks = [
    {"id": 101, "name": "Ram", "marks": 75},
    {"id": 102, "name": "Sita", "marks": 90},
    {"id": 103, "name": "Hari", "marks": 60},
    {"id": 104, "name": "Gita", "marks": 85}
]

sorted_students = sort_student_by_marks(students_with_marks)
print("\nStudents sorted by marks:")

for student in sorted_students:
    print(student["name"], "-", student["marks"])

print("MENU LOOP STARTED")

while True:

    show_menu()

    choice = get_choice()
    

    if choice == "1":
        add_student(students)

    elif choice == "2":
        display_student(students)

    elif choice == "3":
        target_id = int(input("Enter Student Id to search: "))

        student = linear_search(students, target_id)

        if student:
            print("Student Found")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Marks:", student["marks"])
        else:
            print("Student not found")

    elif choice == "4":
        update_student(students)

    elif choice == "5":
        delete_student(students)

    elif choice == "6":
        sorted_students = sort_student_by_marks(students)

        for student in sorted_students:
            print(student["name"], "-", student["marks"])

    elif choice == "7":
        print("Thank you for using Student Record Manager!")
        break

    else:
        print("Invalid choice! Please select 1-7.")

