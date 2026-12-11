# Student Records Manager

A desktop application built with Python and Tkinter to manage student records. It provides a graphical interface for adding, viewing, searching, updating, deleting, and sorting student information.

## Features

- **Dashboard:** Displays total students, average marks, highest marks, and lowest marks.
- **Add Students:** Add new student records with input validation.
- **View Students:** Display student records in a table.
- **Search Students:** Search by student name or student ID.
- **Update Students:** Update a student's marks.
- **Remove Students:** Delete selected student records.
- **Sort Students:** Sort student records by marks.
- **Data Persistence:** Save student records in a JSON file so data remains available after restarting the application.

## Technologies Used

- Python
- Tkinter
- JSON
- Object-oriented GUI widgets
- Basic data structures and sorting algorithms

## Project Structure

```text
student-records-manager/
│
├── algorithms/
│   └── student_sort.py
│
├── data/
│   └── students.json
│
├── desktop_app.py
│
└── README.md
```

## How to Run

1. Make sure Python is installed.
2. Clone this repository:

```bash
git clone https://github.com/pasang111/student-records-manager.git
```

3. Open the project folder:

```bash
cd student-records-manager
```

4. Run the application:

```bash
python desktop_app.py
```

## Data Storage

Student records are stored in `data/students.json`.

Each student record contains:

- Student ID
- Student Name
- Marks

The application reads and updates this JSON file when student records are changed.

## Purpose

This project was developed as a practical Python learning project to apply programming concepts such as lists, dictionaries, functions, file handling, searching, sorting, input validation, and graphical user interface development.

## Future Improvements

- Improve navigation between application sections.
- Add student performance reports.
- Add more dashboard visualizations.
- Package the application as a standalone desktop executable.

---

**Developed as a Python desktop application project.**
