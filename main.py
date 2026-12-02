
import json

from algorithms.bubble_sort import bubble_sort
from algorithms.student_sort import sort_student_by_marks
from algorithms.binary_search import binary_search_by_id


# Function to load students from JSON file
def load_students():
    try:
        with open("data/students.json", "r") as file:
            students = json.load(file)
        return students

    except FileNotFoundError:
        print("Student data file not found!")

        students = [
            {"id": 101, "name": "Ram", "marks": 75},
            {"id": 102, "name": "Sita", "marks": 90},
            {"id": 103, "name": "Hari", "marks": 60},
            {"id": 104, "name": "Gita", "marks": 85}
        ]

        save_students(students)
        return students

# Function to save students into JSON file
def save_students(students):
    with open("data/students.json", "w") as file:
        json.dump(students, file, indent=4)


# Load students from JSON file
students = load_students()


# Function to add a new student
def add_student(students):

    # Get student name from the user
    name = input("Enter student name: ")

    # Check if the name is empty
    if not name:
        print("Student name cannot be empty!!")
        return

    # Check if the student name already exists
    for student in students:
        if student["name"].lower() == name.lower():
            print("Student name already exist!!")
            return

    # Get student marks and handle invalid input
    try:
        marks = int(input("Enter your marks: "))
    except ValueError:
        print("Please enter number only !!")
        return

    # Check if marks are within the valid range
    if marks < 0 or marks > 100:
        print("Marks must be between 0 to 100")
        return

    # Generate a new ID using the last student's ID
    new_id = students[-1]["id"] + 1

    # Create a new student dictionary
    new_student = {"id": new_id, "name": name, "marks": marks}

    # Add the new student to the list
    students.append(new_student)

    print("Student added successfully!!!")
    save_students(students)  # Save updated student list


# Function to display all student records
def display_student(students):

    print("\n--- Student Records ---")

    # Check if the student list is empty
    if not students:
        print("No student records found!")
        return

    # Display each student's details
    for student in students:
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Marks:", student["marks"])
        print("-------------------")


# Function to delete a student
def delete_student(students):

    # Ask the user for the student ID
    target_id = int(input("Enter the Student ID to delete: "))

    # Search for the student using linear search
    student = binary_search_by_id(students, target_id)

    # Delete the student if found
    if student:
        students.remove(student)
        print("Student deleted successfully!")
        save_students(students)  # Save updated student list
    else:
        print("Student not found")


# Function to update student marks
def update_student(students):

    # Get the student ID to update
    target_id = int(input("Enter Student ID to update: "))

    # Search for the student
    student = binary_search_by_id(students, target_id)

    if student:
        # Get new marks from the user
        new_marks = int(input("Enter the new marks: "))

        if new_marks < 0 or new_marks > 100:
            print("Marks must be between 0 and 100")
            return
    
        # Update the student's marks
        student["marks"] = new_marks

        print("Student mark updated Successfully!")
        save_students(students)  # Save updated student list
    else:
        print("Student not found")


# Function to display the main menu
def show_menu():

    print("\n--- STUDENT RECORDS MANAGER ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Sort Students")
    print("7. Exit")


# Function to get the user's menu choice
def get_choice():
    choice = input("Enter your choice: ")

    return choice


# Function to search for a student using their ID
def linear_search(students, target_id):

    # Check each student one by one
    for student in students:
        if student["id"] == target_id:
            return student

    # Return None if the student is not found
    return None


# Function to search for a student using their name
def search_by_name(students, target_name):

    # Compare names without considering uppercase or lowercase
    for student in students:
        if student["name"].lower() == target_name.lower():
            return student

    # Return None if the student is not found
    return None


# Test linear search using student ID
results = linear_search(students, 104)

if results:
    print("Student found!!")
    print("Id", results["id"])
    print("Name", results["name"])
else:
    print("Student not found")


# Test searching for a student using their name
result = search_by_name(students, "hari")

if result:
    print("Student found")
    print("Id:", result["id"])
    print("Name:", result["name"])
else:
    print("Student not found")


# Test bubble sort using a list of numbers
numbers = [5, 2, 8, 1]

# Sort the numbers using bubble sort
sorted_numbers = bubble_sort(numbers)

print("Original list:", numbers)
print("Sorted list:", sorted_numbers)


# Create another student list to test sorting by marks
students_with_marks = [
    {"id": 101, "name": "Ram", "marks": 75},
    {"id": 102, "name": "Sita", "marks": 90},
    {"id": 103, "name": "Hari", "marks": 60},
    {"id": 104, "name": "Gita", "marks": 85}
]

# Sort students according to their marks
sorted_students = sort_student_by_marks(students_with_marks)

print("\nStudents sorted by marks:")

# Display sorted student names and marks
for student in sorted_students:
    print(student["name"], "-", student["marks"])


# Start the main menu loop
print("MENU LOOP STARTED")

while True:

    # Display menu options
    show_menu()

    # Get the user's choice
    choice = get_choice()

    # Add a new student
    if choice == "1":
        add_student(students)

    # Display all students
    elif choice == "2":
        display_student(students)

    # Search for a student using ID
    elif choice == "3":
        target_id = int(input("Enter Student Id to search: "))

        student = binary_search_by_id(students, target_id)

        if student:
            print("Student Found")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Marks:", student["marks"])
        else:
            print("Student not found")

    # Update student marks
    elif choice == "4":
        update_student(students)

    # Delete a student
    elif choice == "5":
        delete_student(students)

    # Sort students according to marks
    elif choice == "6":
        sorted_students = sort_student_by_marks(students)

        for student in sorted_students:
            print(student["name"], "-", student["marks"])

    # Exit the program
    elif choice == "7":
        print("Thank you for using Student Record Manager!")
        break

    # Handle invalid menu choices
    else:
        print("Invalid choice! Please select 1-7.")
