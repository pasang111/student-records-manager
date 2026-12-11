import json
import tkinter as tk
from tkinter import ttk #ttk provides widgets with a more modern, platform-themed appearance
from tkinter import messagebox
from tkinter import simpledialog
from algorithms.student_sort import sort_student_by_marks as sort

with open("data/students.json", "r", encoding="UTF-8") as file:
    students  = json.load(file)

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
sidebar = tk.Frame(root, bg="#1E293B", width=240)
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

app_title.pack(fill="x",padx=20,pady=30) #pady adds vertical spacing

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
main_content.pack(side="left", fill="both", expand=True) #NOTE sideb is used with .pack() to position a widget against a side of its parent container.

#anchor controls alignment within the space allocated to a widget.

# Dashboard heading
dashboard_title = tk.Label(
    main_content,
    text="Dashboard",
    font=("Arial", 24, "bold"),
    bg="#F4F6F9",
    fg="#1E293B"
)
dashboard_title.pack(anchor="w", padx=30, pady=30)

#Frame to hold dashboard
dashboard_card_frame = tk.Frame(
    main_content,
    bg="#F4F6F9"
)
dashboard_card_frame.pack(fill="x",padx=20)

# Create the total students card
total_card = tk.Frame(
    dashboard_card_frame,
    bg="white",
    width=250,
    height=130
)
total_card.pack(side="left", padx=5, pady=10)

# Prevent the card from shrinking
total_card.pack_propagate(False)

# Card heading
total_title = tk.Label(
    total_card,
    text="Total Students",
    font=("Arial", 12),
    bg="white",
    fg = "#64748B"
)
total_title.pack(anchor="w",padx=20,pady=(20,5))

#Student count
total_number = tk.Label(
    total_card,
    text=str(len(students)),
    font=("Arial",28,"bold"),
    bg="white",
    fg="#1E293B"   
)
total_number.pack(anchor="w",padx=20)

#Create the average marks card
average_card = tk.Frame(
    dashboard_card_frame,
    bg="white",
    width=250,
    height=130
)
average_card.pack(side="left", padx=5, pady=10)

#Prevent the card from shrinking
average_card.propagate(False)

#Card heading
average_title = tk.Label(
    average_card,
    text="Average Marks",
    font=("Arial",12),
    bg="White",
    fg="#64748B"
)
average_title.pack(anchor="w",padx=20,pady=(20,5))

#Display average marks
average__number = tk.Label(
    average_card,
    text=f"{average_marks:.2f}", #f allows us to insert a variable into text. .2f displays a number with exactly two decimal places.  
    font=("Arial",28,"bold"),
    bg="White",
    fg="#1E293B"
)
average__number.pack(anchor="w",padx=20)

#Create highest marks card
highest_card = tk.Frame(
    dashboard_card_frame,
    bg="White",
    width=250,
    height=130
)
highest_card.pack(side="left", padx=5, pady=10)

#prevernt from shrinking
highest_card.propagate(False)

#Card heading
highest_title = tk.Label(
    highest_card,
    text="Highest Marks",
    font=("Arial",16),
    bg="White",
    fg="#1E293B"
)
highest_title.pack(anchor="w",padx=20,pady=(20,5))


if students:
    marks = [student["marks"] for student in students]
    highest_marks = max(marks)
else:
    highest_marks = 0

#Display the highest marks
highest_number = tk.Label(
    highest_card,
    text=highest_marks,
    font=("Arial",28,"bold"),
    bg="White",
    fg="#1E293B"
)
highest_number.pack(anchor="w",padx=20)

#Create lowest marks card
lowest_card = tk.Frame(
    dashboard_card_frame,
    bg="White",
    width=250,
    height=130
)
lowest_card.pack(side="left", padx=5, pady=10)

lowest_card.propagate(False)

#Heading for lowest marks
lowest_title = tk.Label(
    lowest_card,
    text="Lowest Marks",
    font=("Arial",16),
    bg="White",
    fg=("#1E293B")
)
lowest_title.pack(anchor="w",padx=20,pady=20)

#For the lowest marks displaying
if students:
    marks = [student["marks"] for student in students]
    lowest_marks = min(marks)
else:
    lowest_marks = 0

#Display the lowest marks
lowest_number = tk.Label(
    lowest_card,
    text=lowest_marks,
    font=("Arial",28,"bold"),
    bg="White",
    fg="#1E293B"
)
lowest_number.pack(anchor="w",padx=20)

#students table heading
table_title = tk.Label(
    main_content,
    text="Student Records",
    font=("Arial",18,"bold"),
    bg="#F4F6F9",
    fg="#1E293B"
)
table_title.pack(anchor="w",padx=30,pady=20)

#Create the search area
search_frame = tk.Frame(main_content, bg="#F4F6F9")
search_frame.pack(fill="x",padx=30,pady=10)

#Search label
search_label = tk.Label(
    search_frame,
    text="Search Students",
    font=("Arial",11),
    bg="#F4F6F9",
    fg="#1E293B"
)
search_label.pack(side="left",padx=(0,10))

#Search Input Field
search_entry = ttk.Entry(
    search_frame,
    width=30,
    font=("Arial",11)
)
search_entry.pack(side="left",padx=5)

#Search for students
def search_student():
    query = search_entry.get().strip() #command=search_student passes the function to the button. It runs when clicked.
# command=search_student() calls the function immediately, which is not what we want

    #Clear the existing table
    for row in student_table.get_children():
        student_table.delete(row)

    #Search for matching students
    for student in students:
        if (
            query.lower() in student["name"].lower()
            or (query.isdigit() and student["id"] == int(query))
        ):
            student_table.insert(
                "",
                "end",
                values=(
                    student["id"],
                    student["name"],
                    student["marks"]
                )
            )
        refresh_dashboard()
        
#Search button
search_button = ttk.Button(
    search_frame,
    text="Search",
    command=search_student
)
search_button.pack(side="left",padx=10)

#Display all the students
def show_all_students():

    search_entry.delete(0, tk.END)
    #Clear the existing table
    for row in student_table.get_children():
        student_table.delete(row)

    #Insert all students
    for student in students:
        student_table.insert(
            "",
            "end",
            values=(
                student["id"],
                student["name"],
                student["marks"]
            )
        )

show_all_button = ttk.Button(
    search_frame,
    text="Show All",
    command=show_all_students
)
show_all_button.pack(side="left",padx=10)

#Create the add student form
add_student_frame = tk.Frame(
    main_content,
    bg="#FFFFFF"
)
add_student_frame.pack(fill="x",padx=30,pady=10)

#Add student from heading
add_student_title = tk.Label(
    add_student_frame,
    text="Add New Student",
    font=("Arial",14,"bold"),
    bg="#FFFFFF",
    fg="#1E293B"
)
add_student_title.grid(
    row=0,
    column=0,
    columnspan=4,
    sticky="w",
    padx=15,
    pady=10
)

#Student ID label
id_label = tk.Label(
    add_student_frame,
    text="Student ID",
    font=("Arial,11"),
    bg="#FFFFFF",
    fg="#1E293B"
)
id_label.grid(
    row=1,
    column=0,
    sticky="w",
    padx=(15, 5),
    pady=10
)

#Student ID input
id_entry = ttk.Entry(
    add_student_frame,
    width=20,
    font=("Arial",11)
)
id_entry.grid(
    row=1,
    column=1,
    sticky="ew",
    padx=5,
    pady=10
)

#Student Name Label
name_label = tk.Label(
    add_student_frame,
    text="Student Name:",
    font=("Arial",11),
    bg="#FFFFFF",
    fg="#1E293B"
)
name_label.grid(
    row=1,
    column=2,
    sticky="w",
    padx=(15, 5),
    pady=10
)

name_entry = ttk.Entry(
    add_student_frame,
    width=20,
    font=("Arial",11)
)
name_entry.grid(
    row=1,
    column=3,
    sticky="ew",
    padx=5,
    pady=10
)

#Student Mark label
mark_label = tk.Label(
    add_student_frame,
    text="Student Marks:",
    font=("Arial",11),
    bg="#FFFFFF",
    fg="#1E293B"
)
mark_label.grid(
    row=2,
    column=0,
    sticky="w",
    padx=(15, 5),
    pady=10
)

#Student Marks input
mark_entry = ttk.Entry(
    add_student_frame,
    width=10,
    font=("Arial",11)
)
mark_entry.grid(
    row=2,
    column=1,
    sticky="ew",
    padx=5,
    pady=10
)

def remove_student():
    selected_item = student_table.selection()

    #Check Weather a student is selected
    if not selected_item:
        messagebox.showwarning(
            "No Selection",
            "Please select a student to remove."
        )
        return

    student_data = student_table.item(selected_item[0])
    student_values = student_data["values"]

    #Get the student id
    student_id = int(student_values[0])

    #Find and remove the student
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            break
            
    #Save updated students list to json
    with open("data/students.json","w",encoding="utf-8") as file:
        json.dump(students,file,indent=4) #"w" overwrites the old JSON file with our updated student list.
    
    #Remove the selected row from the table    
    student_table.delete(selected_item[0])

    refresh_dashboard()

    #Show success message
    messagebox.showinfo(
        "Success",
        "Student Removed Successfully"
    )

def sort_students():

    if not students:
        messagebox.showwarning(
            "Empty List",
            "No Student available to sort"
        )
        return  

    sorted_students = sort(students)

    for row in student_table.get_children(): #get_children() gets all the row id not the data or the values inside it
        student_table.delete(row)

    for student in sorted_students:
        student_table.insert(
            "",
            "end",
            values=(
                student["id"],
                student["name"],
                student["marks"]
            )
        )

sort_button = ttk.Button(
    add_student_frame,
    text="Sort by Marks",
    command=sort_students
)
sort_button.grid(row=3, column=0, padx=5, pady=10, sticky="ew")


def update_student():

    selected_item = student_table.selection()

    if not selected_item:
        messagebox.showwarning(
            "Update Student",
            "Please Select the marks you want to update"
        )    
        return
    
    #Get selected students details
    student_data = student_table.item(selected_item[0])

    student_values = student_data["values"]

    student_id = int(student_values[0])

    #find the selected student
    for student in students:
        if student["id"] == student_id:
            #simpledialog is a popup window that contains an input field where the user can type something.
            new_marks = simpledialog.askinteger( #ask integer is to get an integer number from the user
                "Update Marks",
                "Enter new marks"
            )

            #Check if the user is cancelled
            if new_marks is None:
                return

            #Validate marks
            if new_marks <0 or new_marks >100:
                messagebox.showwarning(
                    "Invalid Marks",
                    "Marks must be between 0 to 100"
                )
                return

            #Update student marks
            student["marks"] = new_marks

            #Save updated records to JSON
            with open("data/students.json","w",encoding="utf-8")as file:
                json.dump(students,file,indent=4)

            #Clear existing rows from the table
            for row in student_table.get_children():
                student_table.delete(row)

            #Insert updatred student records
            for current_student in students:
                student_table.insert(
                    "",
                    "end",
                    values=(
                        current_student["id"],
                        current_student["name"],
                        current_student["marks"]
                    )
                )

            refresh_dashboard()
            
            #Show succeess message
            messagebox.showinfo(
                "Success",
                "Student marks or updated successfully"
            )

update_student_button = ttk.Button(
    add_student_frame,
    text="Update Student",
    command=update_student
)
update_student_button.grid(row=3, column=1, padx=5, pady=10, sticky="ew")

#Add new student
def add_student():
    student_id = id_entry.get()
    student_name = name_entry.get()
    student_marks = mark_entry.get()

    #Check for empty fields
    if not student_id or not student_name or not student_marks:
        messagebox.showwarning(
            "Missing Information",
            "Please fill in all fields."
        )
        return

    try:
        student_id = int(student_id)
        student_marks = int(student_marks)
    except ValueError:
        messagebox.showwarning(
            "Invalid Input",
            "Student ID or Marks must be numbers"
        )
        return

    #Check for duplicate student ID
    for student in students:
        if student["id"] == student_id:
            messagebox.showwarning(
                "Duplicate ID",
                "This Student ID already exists"
            )
            return

    #Validate Student Marks
    if student_marks <0 or student_marks > 100:
        messagebox.showwarning(
            "Invalid Marks",
            "Student marks must be between 0 to 100"
        )
        return

    #Check for duplicate student Name
    for student in students:
        if student["name"] == student_name:
            messagebox.showwarning(
                "Duplicate Name",
                "Student Name already exists please try with different name"
            )
            return  

    new_student = {
        "id":student_id,
        "name":student_name,
        "marks":student_marks
    }
    students.append(new_student)

    with open("data/students.json","w",encoding="UTF-8") as file:
        json.dump(students,file,indent=4)

    student_table.insert(
        "",
        "end",
        values=(student_id,student_name,student_marks)
    )
    refresh_dashboard()

    # Clear input fields
    id_entry.delete(0, tk.END) #The end of the text inside the Entry field.
    name_entry.delete(0, tk.END)
    mark_entry.delete(0, tk.END)

    messagebox.showinfo(
        "Success",
        "Student added successfully!"
    )

    refresh_dashboard()

#Add student button
add_student_button = ttk.Button(
    add_student_frame,
    text="Add Student",
    command=add_student
)
add_student_button.grid(row=3, column=2, padx=5, pady=10, sticky="ew")

remove_student_button = ttk.Button(
    add_student_frame,
    text="Remove Student",
    command=remove_student
)
remove_student_button.grid(row=3, column=3, padx=5, pady=10, sticky="ew")

#Create a frame to hold the table and scrollbar
table_frame = tk.Frame(main_content,bg="#F4F6F9")
table_frame.pack(fill="both",expand=True,padx=30,pady=10)

#Create the Student table
student_table = ttk.Treeview(
    table_frame,
    columns=("ID","Name","Marks"), #We are defining three columns for our table
    show="headings"#This tells Treeview to display our column headings rather than its default tree column.
)

# Style the student table
style = ttk.Style(root)
style.theme_use("clam")

style.configure(
    "Treeview",
    rowheight=32,
    font=("Arial", 11),
    background="white",
    foreground="#1E293B",
    fieldbackground="white"
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 11, "bold"),
    background="#1E293B",
    foreground="white"
)
# Style application buttons
style.configure(
    "TButton",
    font=("Arial", 10, "bold"),
    padding=(10, 6),
    background="#E2E8F0",
    foreground="#1E293B"
)

style.map(
    "TButton",
    background=[("active", "#CBD5E1")]
)

#Create vertical scrollbar
scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=student_table.yview
)

#Connect table to scrollbar
student_table.configure(yscrollcommand=scrollbar.set)

#Display table and scrollbar
student_table.pack(side="left",fill="both",expand=True)
scrollbar.pack(side="right",fill="y")


#Configure table headings
student_table.heading("ID",text="Student ID")
student_table.heading("Name",text="Student Name")
student_table.heading("Marks",text="Marks")

#Configure colum widths
student_table.column("ID",width=100,anchor="center")
student_table.column("Name",width=200,anchor="center")
student_table.column("Marks",width=100,anchor="center")

#Inserting student record into the table
for student in students:
    student_table.insert(
        "",      # Add the row directly to the main table (no parent row).
        "end",   # Add the row after all existing rows (at the bottom).
        values=(
            student["id"],
            student["name"],
            student["marks"]
        )
    )

#Dashboard refresh 
def refresh_dashboard():

    if students:
        marks = [student["marks"] for student in students] #This creates a list containing only the marks of all students.

        average_marks = sum(marks) / len(marks)
        highest_marks = max(marks)
        lowest_marks = min(marks)
    else:
        average_marks = 0
        highest_marks = 0
        lowest_marks = 0

    total_number.config(text=str(len(students))) #tk.label creates new label while .config changes an existing label
    average__number.config(text=f"{average_marks:.2f}")
    highest_number.config(text=highest_marks)
    lowest_number.config(text=lowest_marks)

#Run the interface
root.mainloop()

