from algorithms.bubble_sort import bubble_sort
from algorithms.student_sort import sort_student_by_marks

students = [
    {"id": 101, "name": "Ram"},
    {"id": 102, "name": "Sita"},
    {"id": 103, "name": "Hari"},
    {"id": 104, "name": "Gita"}
]

def add_student(students):
    
    name = input("Enter student name: ")

    new_id = students[-1]["id"] + 1 # Generate a new ID by adding 1 to the last student's ID

    new_student = {"id": new_id, "name": name} # Create a new student dictionary
    
    students.append(new_student)

    print("Student added successfully!!!")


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

for students in sorted_students:
    print(students["name"], "-", students["marks"])