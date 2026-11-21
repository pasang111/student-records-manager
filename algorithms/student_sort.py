def sort_student_by_marks(students):

    students = students.copy()

    n = len(students)

    for i in range(n):
        for j in range(n - i -1):

            if students[j]["marks"] > students[j + 1]["marks"]:
                students[j], students[j + 1] = students[j + 1], students[j]
    
    return students