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