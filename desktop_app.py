import json
import tkinter as tk
from tkinter import ttk #ttk provides widgets with a more modern, platform-themed appearance

with open("data/students.json", "r", encoding="UTF-8") as file:
    students  = json.load(file)

print(students)
print("Total students:", len(students))

# Calculate average student marks
if students:
    average_marks = sum(student["marks"] for student in students) / len(students)
else:
    average_marks = 0

#Create the main application
root = tk.Tk()

#Set the name for the application
root.title("Student Record Manager")

#Set the size of the screen
root.geometry("1100x700")

#Set the minimum size of the screen
root.minsize(900,600)

#Set the background color of the application
root.configure(bg="#F4F6F9")

#Creating the sidebar
sidebar = tk.Frame(root, bg="#1E293B", width=200)
sidebar.pack(side="left", fill="y") #Here fill="x" streches horizantally while fill="y" streches vertically

#prevent the sidebar from srinking
sidebar.propagate(False)

#Application title
app_title = tk.Label(
    sidebar,
    text="Student Manager",
    font=("Arial",16,"bold"),
    bg="#1E293B",
    fg="White",
    anchor="w"
)

app_title.pack(fill="x",padx=30,pady=30) #pady adds vertical spacing

# # Sidebar navigation items
# pack() → places the label inside its parent.
# fill="x" → allows it to fill horizontally.
# padx=20 → adds 20 pixels of space on the left and right.
# pady=12 → adds 12 pixels of space above and below.
dashboard_label = tk.Label(
    sidebar,
    text="Dashboard",
    font=("Arial", 12),
    bg="#1E293B",
    fg="white",
    anchor="w"
)
dashboard_label.pack(fill="x", padx=20, pady=12)

students_label = tk.Label(
    sidebar,
    text="Students",
    font=("Arial", 12),
    bg="#1E293B",
    fg="white",
    anchor="w"
)
students_label.pack(fill="x", padx=20, pady=12)

add_student_label = tk.Label(
    sidebar,
    text="Add Students",
    font=("Arial", 12),
    bg="#1E293B",
    fg="white",
    anchor="w"
)
add_student_label.pack(fill="x", padx=20, pady=12)


# Create the main content area
main_content = tk.Frame(root, bg="#F4F6F9")
main_content.pack(side="left", fill="both", expand=True)

# Dashboard heading
dashboard_title = tk.Label(
    main_content,
    text="Dashboard",
    font=("Arial", 24, "bold"),
    bg="#F4F6F9",
    fg="#1E293B"
)
dashboard_title.pack(anchor="w", padx=30, pady=30)

# Create the total students card
total_card = tk.Frame(
    main_content,
    bg="white",
    width=250,
    height=130
)
total_card.pack(anchor="w", padx=30, pady=10)

# Prevent the card from shrinking
total_card.pack_propagate(False)

# Card heading
total_title = tk.Label(
    total_card,
    text="Total Students",
    font=("Arial", 12),
    bg="white",
    fg="#64748B"
)
total_title.pack(anchor="w", padx=20, pady=(20, 5))

# Student count
total_number = tk.Label(
    total_card,
    text=str(len(students)),
    font=("Arial", 28, "bold"),
    bg="white",
    fg="#1E293B"
)
total_number.pack(anchor="w", padx=20)

# Create the average marks card
average_card = tk.Frame(
    main_content,
    bg="white",
    width=250,
    height=130
)
average_card.pack(anchor="w", padx=30, pady=10)

# Prevent the card from shrinking
average_card.pack_propagate(False)

# Card heading
average_title = tk.Label(
    average_card,
    text="Average Marks",
    font=("Arial", 12),
    bg="white",
    fg="#64748B"
)
average_title.pack(anchor="w", padx=20, pady=(20, 5))

# Display average marks
average_number = tk.Label(
    average_card,
    text=f"{average_marks:.2f}",
    font=("Arial", 28, "bold"),
    bg="white",
    fg="#1E293B"
)
average_number.pack(anchor="w", padx=20)

# Students table heading
table_title = tk.Label(
    main_content,
    text="Student Records",
    font=("Arial", 18, "bold"),
    bg="#F4F6F9",
    fg="#1E293B"
)
table_title.pack(anchor="w", padx=30, pady=(30, 10))

# Create the student table
student_table = ttk.Treeview(
    main_content,
    columns=("ID", "Name", "Marks"),
    show="headings"
)

# Configure table headings
student_table.heading("ID", text="Student ID")
student_table.heading("Name", text="Student Name")
student_table.heading("Marks", text="Marks")

# Configure column widths
student_table.column("ID", width=100, anchor="center")
student_table.column("Name", width=200, anchor="w")
student_table.column("Marks", width=100, anchor="center")

# Display the table
student_table.pack(fill="x", padx=30, pady=10)

#Run the interface
root.mainloop()

