def binary_search_by_id(students, target_id):
    # Initialize two pointers:
    # low = starting index, high = ending index
    low = 0
    high = len(students) - 1

    # Continue searching while the search space is valid
    while low <= high:

        # Find the middle index of the current search space
        # // performs integer division
        mid = (low + high) // 2

        # Check if the middle student's ID matches the target ID
        if students[mid]["id"] == target_id:

            # Target found! Return the student record
            return students[mid]

        # If the middle ID is smaller than the target,
        # eliminate the left half because IDs are sorted
        elif students[mid]["id"] < target_id:
            low = mid + 1

        # If the middle ID is greater than the target,
        # eliminate the right half
        else:
            high = mid - 1

    # If the loop finishes, the target ID does not exist
    return None
