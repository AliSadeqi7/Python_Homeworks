
import tkinter as tk
from tkinter import ttk

# Main Window
root = tk.Tk()
root.title("Course Selection System")
root.geometry("600x600")
root.configure(bg="#eeeeee")


# Course List (12 courses)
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
    "Computer Graphics"
]


# Title
title = tk.Label(
    root,
    text="University Course Selection",
    font=("Arial", 20, "bold"),
    bg="#eeeeee"
)
title.pack(pady=15)


# Main Frame
main_frame = tk.Frame(root, bg="white", padx=20, pady=15)
main_frame.pack(padx=20, pady=10, fill="both", expand=True)


# Semester Label
tk.Label(
    main_frame,
    text="Select Semester:",
    font=("Arial", 12, "bold"),
    bg="white"
).pack(anchor="w", pady=5)


# Semester Combobox
semester_combo = ttk.Combobox(
    main_frame,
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
    state="readonly",
    font=("Arial", 11),
    width=25
)

semester_combo.pack(anchor="w", pady=5)
semester_combo.current(0)


# Course Label
tk.Label(
    main_frame,
    text="Select Your Courses:",
    font=("Arial", 12, "bold"),
    bg="white"
).pack(anchor="w", pady=10)


# Frame for Listbox and Scrollbar
list_frame = tk.Frame(main_frame)
list_frame.pack(fill="x", pady=5)


# Vertical Scrollbar
scrollbar = tk.Scrollbar(
    list_frame,
    orient="vertical"
)
scrollbar.pack(side="right", fill="y")


# Listbox
course_listbox = tk.Listbox(
    list_frame,
    selectmode=tk.MULTIPLE,
    height=8,
    width=45,
    font=("Arial", 11),
    yscrollcommand=scrollbar.set,
    exportselection=False
)

course_listbox.pack(side="left", fill="both", expand=True)


# Connect Scrollbar to Listbox
scrollbar.config(command=course_listbox.yview)


# Insert courses into Listbox
for course in courses:
    course_listbox.insert(tk.END, course)


# Selected Courses Counter
count_label = tk.Label(
    main_frame,
    text="Selected Courses: 0",
    font=("Arial", 11),
    fg="blue",
    bg="white"
)

count_label.pack(pady=10)


# Result Label
result_label = tk.Label(
    main_frame,
    text="Your selected courses will appear here.",
    font=("Arial", 10),
    bg="#eeeeee",
    justify="left",
    anchor="w",
    width=55,
    height=8
)

result_label.pack(pady=10)


# Get Selected Courses Function
def get_selected_courses():

    selected_indexes = course_listbox.curselection()

    selected_courses = [
        course_listbox.get(index)
        for index in selected_indexes
    ]

    return selected_courses


# Handle Listbox Selection
def update_count(event):

    selected_courses = get_selected_courses()

    count_label.config(
        text=f"Selected Courses: {len(selected_courses)}"
    )


# Display Selected Courses
def show_selection():

    selected_courses = get_selected_courses()

    semester = semester_combo.get()

    if not selected_courses:
        result_label.config(
            text="Please select at least one course."
        )
        return

    result = f"Semester: {semester}\n\nSelected Courses:\n"

    for course in selected_courses:
        result += f"- {course}\n"

    result_label.config(text=result)


# Clear Selection
def clear_selection():

    course_listbox.selection_clear(0, tk.END)

    count_label.config(
        text="Selected Courses: 0"
    )

    result_label.config(
        text="Selection Cleared!"
    )


# Bind Selection Event
course_listbox.bind(
    "<<ListboxSelect>>",
    update_count
)


# Buttons Frame
button_frame = tk.Frame(main_frame, bg="white")
button_frame.pack(pady=10)


# Show Button
tk.Button(
    button_frame,
    text="Show Selection",
    command=show_selection,
    width=16,
    bg="lightgreen"
).grid(row=0, column=0, padx=10)


# Clear Button
tk.Button(
    button_frame,
    text="Clear Selection",
    command=clear_selection,
    width=16,
    bg="lightcoral"
).grid(row=0, column=1, padx=10)


# Run Application
root.mainloop()
