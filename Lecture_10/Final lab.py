
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import csv
from contextlib import closing

DB_NAME = "students.db"


def initialize_database():
    with closing(sqlite3.connect(DB_NAME)) as conn:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    department TEXT NOT NULL,
                    semester INTEGER NOT NULL
                        CHECK(semester BETWEEN 1 AND 12)
                )
            """)


def add_student(name, email, department, semester):
    with closing(sqlite3.connect(DB_NAME)) as conn:
        with conn:
            conn.execute("""
                INSERT INTO students
                (name, email, department, semester)
                VALUES (?, ?, ?, ?)
            """, (name, email, department, semester))


def get_students(search=""):
    with closing(sqlite3.connect(DB_NAME)) as conn:
        return conn.execute("""
            SELECT * FROM students
            WHERE name LIKE ?
            ORDER BY id
        """, ('%' + search + '%',)).fetchall()


def update_student(student_id, name, email, department, semester):
    with closing(sqlite3.connect(DB_NAME)) as conn:
        with conn:
            conn.execute("""
                UPDATE students
                SET name=?, email=?, department=?, semester=?
                WHERE id=?
            """, (name, email, department, semester, student_id))


def delete_student(student_id):
    with closing(sqlite3.connect(DB_NAME)) as conn:
        with conn:
            conn.execute(
                "DELETE FROM students WHERE id=?",
                (student_id,)
            )

class StudentManagement:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("850x600")
        self.root.resizable(True, True)

        self.selected_id = None

        self.create_interface()
        self.refresh_students()


    def create_interface(self):

        # Header
        header = tk.Frame(self.root, bg="#263A5A", pady=15)
        header.pack(fill="x")

        tk.Label(
            header,
            text="STUDENT MANAGEMENT SYSTEM",
            font=("Arial", 20, "bold"),
            bg="#263A5A",
            fg="white"
        ).pack()

        # Student Information
        form = tk.LabelFrame(
            self.root,
            text="Student Information",
            padx=15,
            pady=10
        )
        form.pack(fill="x", padx=15, pady=10)

        tk.Label(form, text="Full Name").grid(
            row=0, column=0, sticky="w", pady=5
        )
        self.name_entry = tk.Entry(form, width=30)
        self.name_entry.grid(row=0, column=1, padx=10)

        tk.Label(form, text="Email").grid(
            row=0, column=2, sticky="w"
        )
        self.email_entry = tk.Entry(form, width=30)
        self.email_entry.grid(row=0, column=3, padx=10)

        tk.Label(form, text="Department").grid(
            row=1, column=0, sticky="w", pady=10
        )
        self.department_entry = ttk.Combobox(
            form,
            values=["Information Systems", "Computer Science",
                    "Economics", "Engineering"],
            width=27
        )
        self.department_entry.grid(row=1, column=1, padx=10)

        tk.Label(form, text="Semester").grid(
            row=1, column=2, sticky="w"
        )
        self.semester_entry = ttk.Combobox(
            form,
            values=list(range(1, 13)),
            width=27
        )
        self.semester_entry.grid(row=1, column=3, padx=10)

        # Buttons
        buttons = tk.Frame(self.root)
        buttons.pack(pady=5)

        tk.Button(
            buttons, text="Add Student",
            command=self.add,
            bg="green", fg="white", width=14
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            buttons, text="Update",
            command=self.update,
            width=12
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            buttons, text="Delete",
            command=self.delete,
            bg="red", fg="white", width=12
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            buttons, text="Clear",
            command=self.clear,
            width=12
        ).grid(row=0, column=3, padx=5)

        # Search
        search_frame = tk.LabelFrame(
            self.root,
            text="Search Students",
            padx=10,
            pady=10
        )
        search_frame.pack(fill="x", padx=15, pady=10)

        self.search_entry = tk.Entry(search_frame, width=40)
        self.search_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Search",
            command=self.search
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.refresh_students
        ).pack(side="left", padx=5)

        # Student Records
        records = tk.LabelFrame(
            self.root,
            text="Student Records",
            padx=10,
            pady=10
        )
        records.pack(fill="both", expand=True, padx=15, pady=10)

        columns = ("ID", "Name", "Email", "Department", "Semester")

        self.tree = ttk.Treeview(
            records,
            columns=columns,
            show="headings"
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=140)

        self.tree.pack(fill="both", expand=True)

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_student
        )

        tk.Button(
            self.root,
            text="Export Selected Student (CSV)",
            command=self.export_csv
        ).pack(pady=5)



    def get_form_data(self):

        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        department = self.department_entry.get().strip()
        semester = self.semester_entry.get().strip()

        if not name or not email or not department or not semester:
            messagebox.showwarning(
                "Validation Error",
                "Please fill in all fields."
            )
            return None

        if "@" not in email or "." not in email:
            messagebox.showwarning(
                "Invalid Email",
                "Please enter a valid email address."
            )
            return None

        try:
            semester = int(semester)
            if not 1 <= semester <= 12:
                raise ValueError
        except ValueError:
            messagebox.showwarning(
                "Invalid Semester",
                "Semester must be between 1 and 12."
            )
            return None

        return name, email, department, semester


    def add(self):

        data = self.get_form_data()

        if data is None:
            return

        try:
            add_student(*data)

            messagebox.showinfo(
                "Success",
                "Student added successfully!"
            )

            self.clear()
            self.refresh_students()

        except sqlite3.IntegrityError:
            messagebox.showerror(
                "Database Error",
                "This email already exists."
            )

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))



    def refresh_students(self):

        self.search_entry.delete(0, tk.END)
        self.load_records()

    def load_records(self, search=""):

        for item in self.tree.get_children():
            self.tree.delete(item)

        try:
            for student in get_students(search):
                self.tree.insert("", "end", values=student)

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    # ==================================
    # 7. SEARCH
    # ==================================

    def search(self):

        keyword = self.search_entry.get().strip()
        self.load_records(keyword)



    def select_student(self, event):

        selected = self.tree.selection()

        if not selected:
            return

        values = self.tree.item(selected[0], "values")

        self.selected_id = int(values[0])

        self.clear_entries()

        self.name_entry.insert(0, values[1])
        self.email_entry.insert(0, values[2])
        self.department_entry.set(values[3])
        self.semester_entry.set(values[4])


    def update(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Selection Error",
                "Please select a student first."
            )
            return

        data = self.get_form_data()

        if data is None:
            return

        try:
            update_student(self.selected_id, *data)

            messagebox.showinfo(
                "Success",
                "Student updated successfully!"
            )

            self.clear()
            self.refresh_students()

        except sqlite3.IntegrityError:
            messagebox.showerror(
                "Database Error",
                "This email already belongs to another student."
            )

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))


    def delete(self):

        if self.selected_id is None:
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

            try:
                delete_student(self.selected_id)

                messagebox.showinfo(
                    "Success",
                    "Student deleted successfully!"
                )

                self.clear()
                self.refresh_students()

            except sqlite3.Error as e:
                messagebox.showerror("Database Error", str(e))



    def clear_entries(self):

        self.name_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.department_entry.set("")
        self.semester_entry.set("")

    def clear(self):

        self.clear_entries()
        self.selected_id = None

        for item in self.tree.selection():
            self.tree.selection_remove(item)



    def export_csv(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Export Error",
                "Please select a student first."
            )
            return

        values = self.tree.item(selected[0], "values")

        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")]
        )

        if not file_path:
            return

        try:
            with open(
                file_path,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    "ID", "Name", "Email",
                    "Department", "Semester"
                ])

                writer.writerow(values)

            messagebox.showinfo(
                "Export Success",
                "Student exported successfully!"
            )

        except OSError as e:
            messagebox.showerror("File Error", str(e))




if __name__ == "__main__":

    try:
        initialize_database()

        root = tk.Tk()
        app = StudentManagement(root)
        root.mainloop()

    except sqlite3.Error as e:
        messagebox.showerror(
            "Startup Error",
            f"Database initialization failed:\n{e}"
        )
