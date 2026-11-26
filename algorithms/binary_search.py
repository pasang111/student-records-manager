def binary_search_by_id(students, target_id):
    low = 0
    high = len(students) - 1

    while low <= high:
        
        mid = (low + high) // 2

        if students[mid]["id"] == target_id:
            return students[mid]

        elif students[mid]["id"] < target_id:
            low = mid + 1

        else:
            high = mid - 1

    return None

                                        # wrong id search
# students = [
#     {"id": 101, "name": "Ram", "marks": 75},
#     {"id": 102, "name": "Sita", "marks": 90},
#     {"id": 103, "name": "Hari", "marks": 60},
#     {"id": 104, "name": "Gita", "marks": 85}
# ]

# result = binary_search_by_id(students, 999)

# print(result)

                                        #correct id search
# students = [
#     {"id": 101, "name": "Ram", "marks": 75},
#     {"id": 102, "name": "Sita", "marks": 90},
#     {"id": 103, "name": "Hari", "marks": 60},
#     {"id": 104, "name": "Gita", "marks": 85}
# ]

# result = binary_search_by_id(students, 101)

# print(result)