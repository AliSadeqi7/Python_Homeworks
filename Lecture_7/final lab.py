
import tkinter as tk
from tkinter import messagebox
import csv
import os

# Main Window
root = tk.Tk()
root.title("Interactive Student Form")
root.geometry("600x650")
root.configure(bg="#eeeeee")

# Variables
entries = {}
success_job = None

# Title
title = tk.Label(
    root,
    text="Student Registration Form",
    font=("Arial", 20, "bold"),
    bg="#eeeeee"
)
title.pack(pady=15)

# Main Frame
form_frame = tk.Frame(root, bg="white", padx=25, pady=20)
form_frame.pack(padx=20, pady=10, fill="both", expand=True)


# Helper function: Create input fields
def create_field(label_text, row):
    label = tk.Label(
        form_frame,
        text=label_text,
        font=("Arial", 11),
        bg="white"
    )
    label.grid(row=row, column=0, sticky="w", pady=8)

    entry = tk.Entry(form_frame, font=("Arial", 11), width=35)
    entry.grid(row=row, column=1, pady=8)

    entries[label_text] = entry

    entry.bind("<FocusOut>", validate_field)
    entry.bind("<Return>", move_next)


# Create fields
create_field("Student ID", 0)
create_field("Full Name", 1)
create_field("Email", 2)
create_field("Phone", 3)
create_field("Department", 4)
create_field("Semester", 5)


# Notes
notes_label = tk.Label(
    form_frame,
    text="Notes:",
    bg="white",
    font=("Arial", 11)
)
notes_label.grid(row=6, column=0, sticky="nw", pady=10)

notes = tk.Text(form_frame, width=35, height=4)
notes.grid(row=6, column=1, pady=10)


# Status Label
status = tk.Label(
    root,
    text="Ready",
    font=("Arial", 11),
    fg="blue",
    bg="#eeeeee"
)
status.pack(pady=10)


# Helper: Show temporary message
def show_message(message):
    global success_job

    if success_job is not None:
        root.after_cancel(success_job)

    status.config(text=message, fg="green")

    success_job = root.after(
        3000,
        lambda: status.config(text="Ready", fg="blue")
    )


# Helper: Validate one field
def validate_field(event):
    widget = event.widget

    if widget.get().strip() == "":
        widget.config(bg="#ffcccc")
        status.config(text="This field is required!", fg="red")
    else:
        widget.config(bg="white")


# Helper: Validate all required fields
def validate_form():
    required = ["Student ID", "Full Name", "Email"]

    valid = True

    for field in required:
        value = entries[field].get().strip()

        if value == "":
            entries[field].config(bg="#ffcccc")
            valid = False
        else:
            entries[field].config(bg="white")

    if not valid:
        status.config(text="Please fill required fields!", fg="red")

    return valid


# Helper: Move between fields using Enter
def move_next(event):
    current = event.widget

    if current == notes:
        save_student()
        return "break"

    field_list = list(entries.values())

    if current in field_list:
        index = field_list.index(current)

        if current.get().strip() == "":
            validate_field(event)
            return "break"

        if index < len(field_list) - 1:
            field_list[index + 1].focus_set()
        else:
            notes.focus_set()

    return "break"


# Helper: Save student information
def save_student():
    if not validate_form():
        return

    student_data = [
        entries["Student ID"].get().strip(),
        entries["Full Name"].get().strip(),
        entries["Email"].get().strip(),
        entries["Phone"].get().strip(),
        entries["Department"].get().strip(),
        entries["Semester"].get().strip(),
        notes.get("1.0", "end-1c").strip()
    ]

    file_exists = os.path.exists("students.csv")

    with open("students.csv", "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Student ID", "Full Name", "Email",
                "Phone", "Department", "Semester", "Notes"
            ])

        writer.writerow(student_data)

    show_message("Student Saved Successfully!")


# Helper: Clear form
def clear_form():
    for entry in entries.values():
        entry.delete(0, tk.END)
        entry.config(bg="white")

    notes.delete("1.0", tk.END)

    status.config(text="Form Cleared", fg="blue")


# Helper: Close window
def close_window():
    answer = messagebox.askyesno(
        "Exit",
        "Are you sure you want to exit?"
    )

    if answer:
        root.destroy()


# Keyboard shortcuts
root.bind("<Control-s>", lambda event: save_student())
root.bind("<Control-S>", lambda event: save_student())
root.bind("<Escape>", lambda event: clear_form())

# Window close protocol
root.protocol("WM_DELETE_WINDOW", close_window)


# Buttons
button_frame = tk.Frame(root, bg="#eeeeee")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Save",
    width=12,
    command=save_student
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Clear",
    width=12,
    command=clear_form
).grid(row=0, column=1, padx=10)

tk.Button(
    button_frame,
    text="Exit",
    width=12,
    command=close_window
).grid(row=0, column=2, padx=10)


# Start Application
root.mainloop()
