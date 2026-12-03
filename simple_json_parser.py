
# Read the JSON file as plain text
with open("data/students.json", "r", encoding="utf-8") as file:
    json_text = file.read()

# Display the raw JSON text
print(json_text)

print(type(json_text))

position = json_text.find("{")

print("Opening brace position:", position)

end_position = json_text.find("}")

print("Closing brace position:", end_position)

first_student = json_text[position:end_position + 1]

print("First student record student")
print(first_student)

print("First 10 characters:", json_text[0:10])

print("Total characters:", len(json_text))

name_position = first_student.find('"name"')

print("Name position:", name_position)

colon_position = first_student.find(":",name_position)

print("Name colon position:", colon_position)

name_start = colon_position + 3
name_end = first_student.find('"', name_start)

student_name = first_student[name_start:name_end]
print("student_name:", student_name)

id_position = first_student.find('"id"')
id_colon = first_student.find(":", id_position)

id_start = id_colon + 2
id_end = first_student.find(",", id_start)

student_id = int(first_student[id_start:id_end].strip())

print("Student ID:", student_id)

marks_position = first_student.find('"marks"')
marks_colon = first_student.find(":", marks_position)

marks_start = marks_colon + 2
marks_end = first_student.find("\n", marks_start)

student_marks = int(first_student[marks_start:marks_end].strip())

print("Student marks:", student_marks)

next_position = json_text.find("{", end_position + 1)

print("Second opening brace position:", next_position)

second_end_position = json_text.find("}", next_position)

print("Second closing brace position:", second_end_position)

second_student = json_text[next_position:second_end_position + 1]

print("Second student record:")
print(second_student)


print("\nAll student records:")

position = json_text.find("{")

while position != -1:
    end_position = json_text.find("}", position)

    student_record = json_text[position:end_position + 1]

    # Extract student ID
    id_position = student_record.find('"id"')
    id_colon = student_record.find(":", id_position)
    id_start = id_colon + 2
    id_end = student_record.find(",", id_start)
    student_id = int(student_record[id_start:id_end].strip())

    # Extract student name
    name_position = student_record.find('"name"')
    name_colon = student_record.find(":", name_position)
    name_start = name_colon + 3
    name_end = student_record.find('"', name_start)
    student_name = student_record[name_start:name_end]

    # Extract student marks
    marks_position = student_record.find('"marks"')
    marks_colon = student_record.find(":", marks_position)
    marks_start = marks_colon + 2
    marks_end = student_record.find("}", marks_start)
    student_marks = int(student_record[marks_start:marks_end].strip())

    print("ID:", student_id)
    print("Name:", student_name)
    print("Marks:", student_marks)
    print("--------------------")

    position = json_text.find("{", end_position + 1)