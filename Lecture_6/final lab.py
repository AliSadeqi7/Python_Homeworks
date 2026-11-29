
import tkinter as tk
from tkinter import ttk, messagebox


class StudentRegistration:

    def __init__(self, root):

        self.root = root
        self.root.title("Student Registration System")
        self.root.geometry("750x750")
        self.root.minsize(550, 600)

        # ==========================
        # 1. HEADER SECTION
        # ==========================

        self.header_frame = tk.Frame(
            root,
            bg="navy"
        )
        self.header_frame.pack(fill="x")

        self.title_label = tk.Label(
            self.header_frame,
            text="Student Registration System",
            font=("Arial", 22, "bold"),
            bg="navy",
            fg="white"
        )
        self.title_label.pack(pady=20)

        # ==========================
        # 2. MAIN FRAME
        # ==========================

        self.main_frame = tk.Frame(root)
        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        # Make second column responsive
        self.main_frame.columnconfigure(1, weight=1)

        # ==========================
        # 3. PERSONAL INFORMATION
        # ==========================

        self.personal_frame = tk.LabelFrame(
            self.main_frame,
            text="Personal Information",
            font=("Arial", 12, "bold"),
            padx=15,
            pady=10
        )

        self.personal_frame.grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=5,
            pady=10
        )

        self.personal_frame.columnconfigure(1, weight=1)

        # Student ID
        tk.Label(
            self.personal_frame,
            text="Student ID:"
        ).grid(row=0, column=0, padx=10, pady=8, sticky="w")

        self.id_entry = tk.Entry(self.personal_frame)
        self.id_entry.grid(row=0, column=1, padx=10, pady=8, sticky="ew")

        # Full Name
        tk.Label(
            self.personal_frame,
            text="Full Name:"
        ).grid(row=1, column=0, padx=10, pady=8, sticky="w")

        self.name_entry = tk.Entry(self.personal_frame)
        self.name_entry.grid(row=1, column=1, padx=10, pady=8, sticky="ew")

        # Email
        tk.Label(
            self.personal_frame,
            text="Email:"
        ).grid(row=2, column=0, padx=10, pady=8, sticky="w")

        self.email_entry = tk.Entry(self.personal_frame)
        self.email_entry.grid(row=2, column=1, padx=10, pady=8, sticky="ew")

        # Phone
        tk.Label(
            self.personal_frame,
            text="Phone:"
        ).grid(row=3, column=0, padx=10, pady=8, sticky="w")

        self.phone_entry = tk.Entry(self.personal_frame)
        self.phone_entry.grid(row=3, column=1, padx=10, pady=8, sticky="ew")

        # ==========================
        # 4. ACADEMIC INFORMATION
        # ==========================

        self.academic_frame = tk.LabelFrame(
            self.main_frame,
            text="Academic Information",
            font=("Arial", 12, "bold"),
            padx=15,
            pady=10
        )

        self.academic_frame.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=5,
            pady=10
        )

        self.academic_frame.columnconfigure(1, weight=1)

        # Department
        tk.Label(
            self.academic_frame,
            text="Department:"
        ).grid(row=0, column=0, padx=10, pady=8, sticky="w")

        self.department_combo = ttk.Combobox(
            self.academic_frame,
            values=[
                "Information Systems",
                "Computer Science",
                "Software Engineering",
                "Information Technology"
            ],
            state="readonly"
        )

        self.department_combo.grid(
            row=0,
            column=1,
            padx=10,
            pady=8,
            sticky="ew"
        )

        # Semester
        tk.Label(
            self.academic_frame,
            text="Semester:"
        ).grid(row=1, column=0, padx=10, pady=8, sticky="w")

        self.semester_combo = ttk.Combobox(
            self.academic_frame,
            values=[
                "Semester 1",
                "Semester 2",
                "Semester 3",
                "Semester 4",
                "Semester 5",
                "Semester 6",
                "Semester 7",
                "Semester 8"
            ],
            state="readonly"
        )

        self.semester_combo.grid(
            row=1,
            column=1,
            padx=10,
            pady=8,
            sticky="ew"
        )

        # ==========================
        # 5. NOTES SECTION
        # ==========================

        self.notes_frame = tk.LabelFrame(
            self.main_frame,
            text="Additional Notes",
            font=("Arial", 12, "bold"),
            padx=10,
            pady=10
        )

        self.notes_frame.grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="nsew",
            padx=5,
            pady=10
        )

        self.main_frame.rowconfigure(2, weight=1)

        self.notes_text = tk.Text(
            self.notes_frame,
            height=5,
            font=("Arial", 11),
            wrap="word"
        )

        self.notes_text.pack(
            fill="both",
            expand=True
        )

        # ==========================
        # 6. ACTION SECTION
        # ==========================

        self.action_frame = tk.Frame(self.main_frame)
        self.action_frame.grid(
            row=3,
            column=0,
            columnspan=2,
            pady=15
        )

        self.save_button = tk.Button(
            self.action_frame,
            text="Save",
            width=12,
            bg="green",
            fg="white",
            command=self.save_student
        )
        self.save_button.pack(side="left", padx=10)

        self.clear_button = tk.Button(
            self.action_frame,
            text="Clear",
            width=12,
            command=self.clear_form
        )
        self.clear_button.pack(side="left", padx=10)

        self.exit_button = tk.Button(
            self.action_frame,
            text="Exit",
            width=12,
            command=self.root.destroy
        )
        self.exit_button.pack(side="left", padx=10)

        # ==========================
        # 7. STATUS SECTION
        # ==========================

        self.status_label = tk.Label(
            root,
            text="Ready",
            font=("Arial", 11),
            fg="blue"
        )

        self.status_label.pack(pady=10)

    # ==========================
    # 8. SAVE STUDENT FUNCTION
    # ==========================

    def save_student(self):

        student_id = self.id_entry.get().strip()
        full_name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()

        department = self.department_combo.get()
        semester = self.semester_combo.get()

        notes = self.notes_text.get(
            "1.0", tk.END
        ).strip()

        # Validate required fields

        if not all([
            student_id,
            full_name,
            email,
            phone,
            department,
            semester
        ]):

            self.status_label.config(
                text="Please complete all required fields!",
                fg="red"
            )

            messagebox.showwarning(
                "Validation Error",
                "All personal and academic fields are required."
            )

            return

        if "@" not in email or "." not in email.split("@")[-1]:

            self.status_label.config(
                text="Invalid email address!",
                fg="red"
            )

            messagebox.showerror(
                "Validation Error",
                "Please enter a valid email address."
            )

            return

        # Create student record

        record = (
            f"Student ID: {student_id}\n"
            f"Full Name: {full_name}\n"
            f"Email: {email}\n"
            f"Phone: {phone}\n"
            f"Department: {department}\n"
            f"Semester: {semester}\n"
            f"Notes: {notes}\n"
            f"{'-' * 40}\n"
        )

        # Save record to file

        try:

            with open(
                "students.txt",
                "a",
                encoding="utf-8"
            ) as file:

                file.write(record)

        except OSError as error:

            self.status_label.config(
                text="Could not save student record!",
                fg="red"
            )

            messagebox.showerror(
                "File Error",
                str(error)
            )

        else:

            self.status_label.config(
                text="Student registered successfully!",
                fg="green"
            )

            messagebox.showinfo(
                "Success",
                "Student information saved successfully!"
            )

    # ==========================
    # 9. CLEAR FORM FUNCTION
    # ==========================

    def clear_form(self):

        self.id_entry.delete(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)

        self.department_combo.set("")
        self.semester_combo.set("")

        self.notes_text.delete("1.0", tk.END)

        self.status_label.config(
            text="All fields cleared!",
            fg="blue"
        )


if __name__ == "__main__":

    root = tk.Tk()

    app = StudentRegistration(root)

    root.mainloop()
