
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


# ==================================
# 1. Database Connection
# ==================================

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    department TEXT NOT NULL,
    semester INTEGER NOT NULL
)
""")

conn.commit()


# ==================================
# 2. Main Window
# ==================================

root = tk.Tk()
root.title("Student Management System")
root.geometry("850x600")
root.resizable(True, True)

selected_id = None


# ==================================
# 3. Functions
# ==================================

def load_students(search=""):
    """Display students in Treeview."""

    for item in tree.get_children():
        tree.delete(item)

    cursor.execute("""
        SELECT * FROM students
        WHERE name LIKE ?
        ORDER BY id
    """, ("%" + search + "%",))

    records = cursor.fetchall()

    for record in records:
        tree.insert("", tk.END, values=record)


def clear_form():
    """Clear all form fields."""

    global selected_id
    selected_id = None

    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    department_combo.set("")
    semester_combo.set("")

    for item in tree.selection():
        tree.selection_remove(item)


def validate_form():
    """Check required fields."""

    name = name_entry.get().strip()
    email = email_entry.get().strip()
    department = department_combo.get().strip()
    semester = semester_combo.get().strip()

    if not name or not email or not department or not semester:
        messagebox.showwarning(
            "Validation Error",
            "Please fill in all fields."
        )
        return False

    if "@" not in email or "." not in email.split("@")[-1]:
        messagebox.showwarning(
            "Validation Error",
            "Please enter a valid email address."
        )
        return False

    return True


# ==================================
# 4. Add Student
# ==================================

def add_student():

    if not validate_form():
        return

    try:
        cursor.execute("""
            INSERT INTO students
            (name, email, department, semester)
            VALUES (?, ?, ?, ?)
        """, (
            name_entry.get().strip(),
            email_entry.get().strip(),
            department_combo.get(),
            int(semester_combo.get())
        ))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Student added successfully!"
        )

        clear_form()
        load_students()

    except sqlite3.IntegrityError:
        messagebox.showerror(
            "Duplicate Email",
            "This email already exists!"
        )


# ==================================
# 5. Select and Load Student
# ==================================

def select_student(event):

    global selected_id

    selected = tree.selection()

    if not selected:
        return

    values = tree.item(selected[0], "values")

    selected_id = int(values[0])

    name_entry.delete(0, tk.END)
    name_entry.insert(0, values[1])

    email_entry.delete(0, tk.END)
    email_entry.insert(0, values[2])

    department_combo.set(values[3])
    semester_combo.set(values[4])


# ==================================
# 6. Update Student
# ==================================

def update_student():

    if selected_id is None:
        messagebox.showwarning(
            "Selection Error",
            "Please select a student first."
        )
        return

    if not validate_form():
        return

    try:
        cursor.execute("""
            UPDATE students
            SET name = ?,
                email = ?,
                department = ?,
                semester = ?
            WHERE id = ?
        """, (
            name_entry.get().strip(),
            email_entry.get().strip(),
            department_combo.get(),
            int(semester_combo.get()),
            selected_id
        ))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Student updated successfully!"
        )

        clear_form()
        load_students()

    except sqlite3.IntegrityError:
        messagebox.showerror(
            "Duplicate Email",
            "This email belongs to another student!"
        )


# ==================================
# 7. Delete Student
# ==================================

def delete_student():

    if selected_id is None:
        messagebox.showwarning(
            "Selection Error",
            "Please select a student first."
        )
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this student?"
    )

    if confirm:
        cursor.execute(
            "DELETE FROM students WHERE id = ?",
            (selected_id,)
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Student deleted successfully!"
        )

        clear_form()
        load_students()


# ==================================
# 8. Search Student
# ==================================

def search_student():

    search_text = search_entry.get().strip()

    load_students(search_text)


def show_all_students():

    search_entry.delete(0, tk.END)
    load_students()


# ==================================
# 9. Form Section
# ==================================

form_frame = ttk.LabelFrame(
    root,
    text="Student Information",
    padding=15
)

form_frame.pack(fill="x", padx=15, pady=10)

# Name
ttk.Label(form_frame, text="Full Name:").grid(
    row=0, column=0, padx=10, pady=8, sticky="w"
)

name_entry = ttk.Entry(form_frame, width=30)
name_entry.grid(row=0, column=1, padx=10, pady=8)

# Email
ttk.Label(form_frame, text="Email:").grid(
    row=0, column=2, padx=10, pady=8, sticky="w"
)

email_entry = ttk.Entry(form_frame, width=30)
email_entry.grid(row=0, column=3, padx=10, pady=8)

# Department
ttk.Label(form_frame, text="Department:").grid(
    row=1, column=0, padx=10, pady=8, sticky="w"
)

department_combo = ttk.Combobox(
    form_frame,
    values=[
        "Information Systems",
        "Computer Science",
        "Software Engineering",
        "Business"
    ],
    state="readonly",
    width=27
)

department_combo.grid(row=1, column=1, padx=10, pady=8)

# Semester
ttk.Label(form_frame, text="Semester:").grid(
    row=1, column=2, padx=10, pady=8, sticky="w"
)

semester_combo = ttk.Combobox(
    form_frame,
    values=[1, 2, 3, 4, 5, 6, 7, 8],
    state="readonly",
    width=27
)

semester_combo.grid(row=1, column=3, padx=10, pady=8)


# ==================================
# 10. Buttons
# ==================================

button_frame = ttk.Frame(root)
button_frame.pack(pady=10)

ttk.Button(
    button_frame,
    text="Add Student",
    command=add_student
).grid(row=0, column=0, padx=5)

ttk.Button(
    button_frame,
    text="Update Student",
    command=update_student
).grid(row=0, column=1, padx=5)

ttk.Button(
    button_frame,
    text="Delete Student",
    command=delete_student
).grid(row=0, column=2, padx=5)

ttk.Button(
    button_frame,
    text="Clear Form",
    command=clear_form
).grid(row=0, column=3, padx=5)


# ==================================
# 11. Search Section
# ==================================

search_frame = ttk.LabelFrame(
    root,
    text="Search Students",
    padding=10
)

search_frame.pack(fill="x", padx=15, pady=10)

search_entry = ttk.Entry(search_frame, width=35)
search_entry.pack(side="left", padx=10)

ttk.Button(
    search_frame,
    text="Search",
    command=search_student
).pack(side="left", padx=5)

ttk.Button(
    search_frame,
    text="Show All",
    command=show_all_students
).pack(side="left", padx=5)


# ==================================
# 12. Treeview Section
# ==================================

table_frame = ttk.LabelFrame(
    root,
    text="Student Records",
    padding=10
)

table_frame.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)

columns = (
    "ID",
    "Name",
    "Email",
    "Department",
    "Semester"
)

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for column in columns:
    tree.heading(column, text=column)
    tree.column(column, width=140, anchor="center")

tree.pack(fill="both", expand=True)

tree.bind("<<TreeviewSelect>>", select_student)


def close_application():

    conn.close()
    root.destroy()


root.protocol("WM_DELETE_WINDOW", close_application)

load_students()


root.mainloop()
