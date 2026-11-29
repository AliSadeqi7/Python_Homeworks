
import tkinter as tk
from tkinter import ttk, messagebox

# Main Window
root = tk.Tk()
root.title("Student Preferences Form")
root.geometry("650x850")
root.configure(bg="#eeeeee")

# Variables
name_var = tk.StringVar()
department_var = tk.StringVar(value="Select Department")
study_mode_var = tk.StringVar(value="Online")
email_var = tk.BooleanVar()
sms_var = tk.BooleanVar()
phone_var = tk.BooleanVar()
experience_var = tk.IntVar(value=0)


# Title
title = tk.Label(
    root,
    text="Student Preferences Form",
    font=("Arial", 20, "bold"),
    bg="#eeeeee"
)
title.pack(pady=15)


# Main Frame
main_frame = tk.Frame(root, bg="#eeeeee")
main_frame.pack(padx=20, fill="both", expand=True)


# 1. Student Information LabelFrame
info_frame = tk.LabelFrame(
    main_frame,
    text="Student Information",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)
info_frame.pack(fill="x", pady=8)


# Student Name
tk.Label(
    info_frame,
    text="Student Name:",
    bg="white"
).grid(row=0, column=0, sticky="w", pady=8)

name_entry = tk.Entry(
    info_frame,
    textvariable=name_var,
    width=35
)
name_entry.grid(row=0, column=1, pady=8)


# Department Combobox
tk.Label(
    info_frame,
    text="Department:",
    bg="white"
).grid(row=1, column=0, sticky="w", pady=8)

department_combo = ttk.Combobox(
    info_frame,
    textvariable=department_var,
    values=[
        "Information Systems",
        "Computer Science",
        "Software Engineering",
        "Information Technology"
    ],
    state="readonly",
    width=32
)
department_combo.grid(row=1, column=1, pady=8)


# 2. Study Mode LabelFrame
study_frame = tk.LabelFrame(
    main_frame,
    text="Study Mode",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)
study_frame.pack(fill="x", pady=8)


# RadioButtons
tk.Radiobutton(
    study_frame,
    text="Online",
    variable=study_mode_var,
    value="Online",
    bg="white"
).pack(anchor="w")

tk.Radiobutton(
    study_frame,
    text="On Campus",
    variable=study_mode_var,
    value="On Campus",
    bg="white"
).pack(anchor="w")

tk.Radiobutton(
    study_frame,
    text="Hybrid",
    variable=study_mode_var,
    value="Hybrid",
    bg="white"
).pack(anchor="w")


# 3. Communication Preferences
communication_frame = tk.LabelFrame(
    main_frame,
    text="Communication Preferences",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)
communication_frame.pack(fill="x", pady=8)


# Checkbuttons
tk.Checkbutton(
    communication_frame,
    text="Email",
    variable=email_var,
    bg="white"
).pack(anchor="w")

tk.Checkbutton(
    communication_frame,
    text="SMS",
    variable=sms_var,
    bg="white"
).pack(anchor="w")

tk.Checkbutton(
    communication_frame,
    text="Phone Call",
    variable=phone_var,
    bg="white"
).pack(anchor="w")


# 4. Programming Experience
experience_frame = tk.LabelFrame(
    main_frame,
    text="Programming Experience (0-10)",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)
experience_frame.pack(fill="x", pady=8)


# Scale
experience_scale = tk.Scale(
    experience_frame,
    from_=0,
    to=10,
    orient="horizontal",
    variable=experience_var,
    length=350
)
experience_scale.pack(anchor="w")


# 5. Programming Skills
skills_frame = tk.LabelFrame(
    main_frame,
    text="Programming Skills (Select Multiple)",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)
skills_frame.pack(fill="x", pady=8)


# Listbox
skills_listbox = tk.Listbox(
    skills_frame,
    selectmode=tk.MULTIPLE,
    height=5,
    width=40,
    exportselection=False
)

skills_listbox.pack(side="left", pady=5)

# Skills
skills = [
    "Python",
    "Java",
    "C++",
    "HTML and CSS",
    "JavaScript",
    "SQL",
    "PHP",
    "C#"
]

for skill in skills:
    skills_listbox.insert(tk.END, skill)


# 6. Summary LabelFrame
summary_frame = tk.LabelFrame(
    main_frame,
    text="Student Summary",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)
summary_frame.pack(fill="x", pady=8)


summary_label = tk.Label(
    summary_frame,
    text="Your information will appear here.",
    bg="#eeeeee",
    justify="left",
    anchor="w",
    width=65,
    height=9
)
summary_label.pack(pady=5)


# Get Selected Skills
def get_selected_skills():

    indexes = skills_listbox.curselection()

    selected_skills = [
        skills_listbox.get(index)
        for index in indexes
    ]

    return selected_skills


# Validation Function
def validate_form():

    if name_var.get().strip() == "":
        messagebox.showwarning(
            "Validation Error",
            "Please enter your name."
        )
        name_entry.focus_set()
        return False

    if department_var.get() == "Select Department":
        messagebox.showwarning(
            "Validation Error",
            "Please select a department."
        )
        department_combo.focus_set()
        return False

    return True


# Display Summary Function
def show_summary():

    if not validate_form():
        return

    name = name_var.get().strip()
    department = department_var.get()
    study_mode = study_mode_var.get()

    # Communication Preferences
    communication = []

    if email_var.get():
        communication.append("Email")

    if sms_var.get():
        communication.append("SMS")

    if phone_var.get():
        communication.append("Phone Call")

    if not communication:
        communication_text = "None"
    else:
        communication_text = ", ".join(communication)

    # Programming Experience
    experience = experience_var.get()

    # Selected Skills
    selected_skills = get_selected_skills()

    if not selected_skills:
        skills_text = "None"
    else:
        skills_text = ", ".join(selected_skills)

    # Structured Summary
    summary = (
        f"Student Name: {name}\n"
        f"Department: {department}\n"
        f"Study Mode: {study_mode}\n"
        f"Communication: {communication_text}\n"
        f"Programming Experience: {experience}/10\n"
        f"Programming Skills: {skills_text}"
    )

    summary_label.config(text=summary)


# Clear Form Function
def clear_form():

    name_var.set("")
    department_var.set("Select Department")
    study_mode_var.set("Online")

    email_var.set(False)
    sms_var.set(False)
    phone_var.set(False)

    experience_var.set(0)

    skills_listbox.selection_clear(0, tk.END)

    summary_label.config(
        text="Form has been cleared."
    )

    name_entry.focus_set()


# Buttons
button_frame = tk.Frame(main_frame, bg="#eeeeee")
button_frame.pack(pady=15)

tk.Button(
    button_frame,
    text="Submit Preferences",
    command=show_summary,
    width=18,
    bg="lightgreen"
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Clear Form",
    command=clear_form,
    width=15,
    bg="lightcoral"
).grid(row=0, column=1, padx=10)


# Run Application
root.mainloop()
