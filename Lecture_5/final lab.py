
import tkinter as tk
from tkinter import messagebox


class PersonalInformationForm:

    def __init__(self, root):

        self.root = root
        self.root.title("Personal Information Form")
        self.root.geometry("600x550")
        self.root.minsize(450, 450)

        # 1. Header Frame
        self.header_frame = tk.Frame(
            self.root,
            bg="navy"
        )
        self.header_frame.pack(fill="x")

        self.heading_label = tk.Label(
            self.header_frame,
            text="Personal Information Form",
            font=("Arial", 20, "bold"),
            bg="navy",
            fg="white"
        )
        self.heading_label.pack(pady=20)

        # 2. Main Frame
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        # 3. Form Frame
        self.form_frame = tk.Frame(self.main_frame)
        self.form_frame.pack(fill="both", expand=True)

        # Configure responsive column
        self.form_frame.columnconfigure(1, weight=1)

        # 4. Create Labels
        labels = [
            "Full Name:",
            "Student ID:",
            "Email:",
            "Department:",
            "Semester:",
            "Phone:"
        ]

        for row, label_text in enumerate(labels):

            label = tk.Label(
                self.form_frame,
                text=label_text,
                font=("Arial", 12)
            )

            label.grid(
                row=row,
                column=0,
                padx=10,
                pady=12,
                sticky="w"
            )

        # 5. Create Entry widgets
        self.full_name_entry = tk.Entry(self.form_frame)
        self.student_id_entry = tk.Entry(self.form_frame)
        self.email_entry = tk.Entry(self.form_frame)
        self.department_entry = tk.Entry(self.form_frame)
        self.semester_entry = tk.Entry(self.form_frame)
        self.phone_entry = tk.Entry(self.form_frame)

        # 6. Arrange Entry widgets using grid()
        self.entries = [
            self.full_name_entry,
            self.student_id_entry,
            self.email_entry,
            self.department_entry,
            self.semester_entry,
            self.phone_entry
        ]

        for row, entry in enumerate(self.entries):

            entry.grid(
                row=row,
                column=1,
                padx=10,
                pady=12,
                sticky="ew"
            )

        # 7. Footer Frame
        self.footer_frame = tk.Frame(self.root)
        self.footer_frame.pack(fill="x", pady=15)

        # 8. Save Button
        self.save_button = tk.Button(
            self.footer_frame,
            text="Save",
            width=12,
            command=self.save_information
        )
        self.save_button.pack(side="left", padx=20)

        # 9. Clear Button
        self.clear_button = tk.Button(
            self.footer_frame,
            text="Clear",
            width=12,
            command=self.clear_information
        )
        self.clear_button.pack(side="left", padx=10)

        # 10. Exit Button
        self.exit_button = tk.Button(
            self.footer_frame,
            text="Exit",
            width=12,
            command=self.root.destroy
        )
        self.exit_button.pack(side="left", padx=10)

    # 11. Save Information Function
    def save_information(self):

        full_name = self.full_name_entry.get()
        student_id = self.student_id_entry.get()
        email = self.email_entry.get()
        department = self.department_entry.get()
        semester = self.semester_entry.get()
        phone = self.phone_entry.get()

        print("\n===== Personal Information =====")
        print("Full Name:", full_name)
        print("Student ID:", student_id)
        print("Email:", email)
        print("Department:", department)
        print("Semester:", semester)
        print("Phone:", phone)

        messagebox.showinfo(
            "Success",
            "Information saved successfully!"
        )

    # 12. Clear Information Function
    def clear_information(self):

        for entry in self.entries:
            entry.delete(0, tk.END)


# 13. Run Application
if __name__ == "__main__":

    root = tk.Tk()

    app = PersonalInformationForm(root)

    root.mainloop()
