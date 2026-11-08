from algorithms.bubble_sort import bubble_sort

students = [
    {"id": 101, "name": "Ram"},
    {"id": 102, "name": "Sita"},
    {"id": 103, "name": "Hari"},
    {"id": 104, "name": "Gita"}
]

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