
import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

# ==============================
# 1. Main Window
# ==============================

root = tk.Tk()
root.title("University Course Registration")
root.geometry("750x850")
root.minsize(600, 700)
root.configure(bg="#eeeeee")

# Variables
student_id_var = tk.StringVar()
name_var = tk.StringVar()
department_var = tk.StringVar()

semester_var = tk.StringVar(value="Semester 1")
study_mode_var = tk.StringVar(value="On Campus")

email_var = tk.BooleanVar()
sms_var = tk.BooleanVar()
notification_var = tk.BooleanVar()

priority_var = tk.IntVar(value=5)

# Course List
courses = [
    "Python Programming",
    "Java Programming",
    "Database Systems",
    "Computer Networks",
    "Operating Systems",
    "Web Development",
    "Data Structures",
    "Software Engineering",
    "Information Systems",
    "Cyber Security",
    "Artificial Intelligence",
    "Computer Graphics",
    "Computer Architecture",
    "Data Science",
    "Mobile Application Development"
]


# ==============================
# 2. Main Title
# ==============================

title = tk.Label(
    root,
    text="University Course Registration",
    font=("Arial", 20, "bold"),
    bg="#eeeeee"
)

title.pack(pady=15)


# Main Container
main_frame = tk.Frame(root, bg="#eeeeee")
main_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)


# ==============================
# 3. Student Information
# ==============================

student_frame = tk.LabelFrame(
    main_frame,
    text="Student Information",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)

student_frame.pack(fill="x", pady=8)

student_frame.columnconfigure(1, weight=1)


# Student ID
tk.Label(
    student_frame,
    text="Student ID:",
    bg="white"
).grid(row=0, column=0, sticky="w", pady=7)

id_entry = tk.Entry(
    student_frame,
    textvariable=student_id_var
)

id_entry.grid(
    row=0, column=1,
    sticky="ew", pady=7
)


# Student Name
tk.Label(
    student_frame,
    text="Full Name:",
    bg="white"
).grid(row=1, column=0, sticky="w", pady=7)

name_entry = tk.Entry(
    student_frame,
    textvariable=name_var
)

name_entry.grid(
    row=1, column=1,
    sticky="ew", pady=7
)


# Department
tk.Label(
    student_frame,
    text="Department:",
    bg="white"
).grid(row=2, column=0, sticky="w", pady=7)

department_combo = ttk.Combobox(
    student_frame,
    textvariable=department_var,
    values=[
        "Information Systems",
        "Computer Science",
        "Software Engineering",
        "Information Technology"
    ],
    state="readonly"
)

department_combo.grid(
    row=2, column=1,
    sticky="ew", pady=7
)


# ==============================
# 4. Course Selection
# ==============================

course_frame = tk.LabelFrame(
    main_frame,
    text="Course Selection",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)

course_frame.pack(fill="both", expand=True, pady=8)

course_frame.columnconfigure(0, weight=1)
course_frame.rowconfigure(0, weight=1)


# Nested Frame
list_frame = tk.Frame(course_frame)
list_frame.grid(row=0, column=0, sticky="nsew")

list_frame.columnconfigure(0, weight=1)
list_frame.rowconfigure(0, weight=1)


# Scrollbar
scrollbar = tk.Scrollbar(
    list_frame,
    orient="vertical"
)

scrollbar.grid(row=0, column=1, sticky="ns")


# Listbox
course_listbox = tk.Listbox(
    list_frame,
    selectmode=tk.MULTIPLE,
    height=6,
    font=("Arial", 11),
    exportselection=False,
    yscrollcommand=scrollbar.set
)

course_listbox.grid(
    row=0, column=0,
    sticky="nsew"
)

scrollbar.config(
    command=course_listbox.yview
)


# Insert Courses
for course in courses:
    course_listbox.insert(tk.END, course)


# Selected Course Counter
course_count_label = tk.Label(
    course_frame,
    text="Selected Courses: 0",
    bg="white",
    fg="blue"
)

course_count_label.grid(
    row=1, column=0,
    sticky="w", pady=8
)


# Update Counter
def update_course_count(event):
    count = len(course_listbox.curselection())

    course_count_label.config(
        text=f"Selected Courses: {count}"
    )


course_listbox.bind(
    "<<ListboxSelect>>",
    update_course_count
)


# ==============================
# 5. Semester and Study Mode
# ==============================

academic_frame = tk.LabelFrame(
    main_frame,
    text="Academic Preferences",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)

academic_frame.pack(fill="x", pady=8)


# Nested Frames
semester_frame = tk.Frame(
    academic_frame,
    bg="white"
)

semester_frame.pack(
    side="left",
    fill="x",
    expand=True,
    padx=5
)


study_frame = tk.Frame(
    academic_frame,
    bg="white"
)

study_frame.pack(
    side="left",
    fill="x",
    expand=True,
    padx=5
)


# Semester Combobox
tk.Label(
    semester_frame,
    text="Semester:",
    bg="white"
).pack(anchor="w")

semester_combo = ttk.Combobox(
    semester_frame,
    textvariable=semester_var,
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

semester_combo.pack(fill="x", pady=5)


# Study Mode
tk.Label(
    study_frame,
    text="Study Mode:",
    bg="white"
).pack(anchor="w")

for mode in ["On Campus", "Online", "Hybrid"]:

    tk.Radiobutton(
        study_frame,
        text=mode,
        variable=study_mode_var,
        value=mode,
        bg="white"
    ).pack(anchor="w")


# ==============================
# 6. Communication Preferences
# ==============================

preferences_frame = tk.LabelFrame(
    main_frame,
    text="Communication Preferences",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)

preferences_frame.pack(fill="x", pady=8)


tk.Checkbutton(
    preferences_frame,
    text="Email Notifications",
    variable=email_var,
    bg="white"
).pack(anchor="w")

tk.Checkbutton(
    preferences_frame,
    text="SMS Notifications",
    variable=sms_var,
    bg="white"
).pack(anchor="w")

tk.Checkbutton(
    preferences_frame,
    text="Desktop Notifications",
    variable=notification_var,
    bg="white"
).pack(anchor="w")


# ==============================
# 7. Priority / Experience
# ==============================

priority_frame = tk.LabelFrame(
    main_frame,
    text="Priority / Experience Level",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)

priority_frame.pack(fill="x", pady=8)


priority_scale = tk.Scale(
    priority_frame,
    from_=0,
    to=10,
    orient="horizontal",
    variable=priority_var,
    length=350
)

priority_scale.pack(anchor="w")


# ==============================
# 8. Summary Area
# ==============================

summary_frame = tk.LabelFrame(
    main_frame,
    text="Registration Summary",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)

summary_frame.pack(fill="x", pady=8)


summary_label = tk.Label(
    summary_frame,
    text="Registration information will appear here.",
    bg="#eeeeee",
    justify="left",
    anchor="w",
    height=8
)

summary_label.pack(fill="x", pady=5)


# ==============================
# 9. Helper Functions
# ==============================

# Get Selected Courses
def get_selected_courses():

    indexes = course_listbox.curselection()

    selected = [
        course_listbox.get(index)
        for index in indexes
    ]

    return selected


# Validate Student Information
def validate_form():

    if student_id_var.get().strip() == "":
        messagebox.showwarning(
            "Validation Error",
            "Please enter Student ID."
        )
        id_entry.focus_set()
        return False

    if name_var.get().strip() == "":
        messagebox.showwarning(
            "Validation Error",
            "Please enter Student Name."
        )
        name_entry.focus_set()
        return False

    if not department_var.get():
        messagebox.showwarning(
            "Validation Error",
            "Please select Department."
        )
        department_combo.focus_set()
        return False

    if not get_selected_courses():
        messagebox.showwarning(
            "Validation Error",
            "Please select at least one course."
        )
        return False

    return True


# Collect Registration Data
def collect_data():

    preferences = []

    if email_var.get():
        preferences.append("Email")

    if sms_var.get():
        preferences.append("SMS")

    if notification_var.get():
        preferences.append("Desktop")

    selected_preferences = (
        ", ".join(preferences) if preferences else "None"
    )

    data = {
        "Student ID": student_id_var.get().strip(),
        "Name": name_var.get().strip(),
        "Department": department_var.get(),
        "Courses": ", ".join(get_selected_courses()),
        "Semester": semester_var.get(),
        "Study Mode": study_mode_var.get(),
        "Preferences": selected_preferences,
        "Priority": priority_var.get()
    }

    return data


# Display Summary
def display_summary(data):

    summary = (
        f"Student ID: {data['Student ID']}\n"
        f"Name: {data['Name']}\n"
        f"Department: {data['Department']}\n"
        f"Courses: {data['Courses']}\n"
        f"Semester: {data['Semester']}\n"
        f"Study Mode: {data['Study Mode']}\n"
        f"Preferences: {data['Preferences']}\n"
        f"Priority: {data['Priority']}/10"
    )

    summary_label.config(text=summary)


# Save Registration to CSV
def save_registration(data):

    filename = "course_registrations.csv"

    file_exists = os.path.exists(filename)

    with open(
        filename,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=data.keys()
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(data)


# ==============================
# 10. Register Function
# ==============================

def register_student():

    if not validate_form():
        return

    data = collect_data()

    try:
        save_registration(data)

        display_summary(data)

        messagebox.showinfo(
            "Success",
            "Student Registration Successful!"
        )

    except OSError as error:
        messagebox.showerror(
            "File Error",
            f"Could not save registration:\n{error}"
        )


# ==============================
# 11. Clear Function
# ==============================

def clear_form():

    student_id_var.set("")
    name_var.set("")
    department_var.set("")

    course_listbox.selection_clear(0, tk.END)

    semester_var.set("Semester 1")
    study_mode_var.set("On Campus")

    email_var.set(False)
    sms_var.set(False)
    notification_var.set(False)

    priority_var.set(5)

    course_count_label.config(
        text="Selected Courses: 0"
    )

    summary_label.config(
        text="Form Cleared."
    )

    id_entry.focus_set()


# ==============================
# 12. Exit Function
# ==============================

def exit_application():

    answer = messagebox.askyesno(
        "Exit",
        "Are you sure you want to exit?"
    )

    if answer:
        root.destroy()


# ==============================
# 13. Action Buttons
# ==============================

button_frame = tk.Frame(
    main_frame,
    bg="#eeeeee"
)

button_frame.pack(pady=15)


tk.Button(
    button_frame,
    text="Register",
    command=register_student,
    width=15,
    bg="lightgreen"
).grid(row=0, column=0, padx=8)


tk.Button(
    button_frame,
    text="Clear",
    command=clear_form,
    width=15,
    bg="lightyellow"
).grid(row=0, column=1, padx=8)


tk.Button(
    button_frame,
    text="Exit",
    command=exit_application,
    width=15,
    bg="lightcoral"
).grid(row=0, column=2, padx=8)


# Window Close Protocol
root.protocol(
    "WM_DELETE_WINDOW",
    exit_application
)


# ==============================
# 14. Run Application
# ==============================

root.mainloop()
